import io
from flask import request, jsonify, send_file
from apps import DDetBlueprint
from db.services.research_paper_service import ResearchPaperService
from db import engine
from sqlalchemy.orm import Session
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from datetime import datetime

research_paper_bp = DDetBlueprint("research_paper", __name__, url_prefix="/research/paperinfo")


@research_paper_bp.route("/create", methods=["POST"])
def create_paper():
    try:
        with Session(engine) as db:
            data = request.json
            paper = ResearchPaperService.create_paper(db, data)
            return jsonify({"code": 200, "msg": "新增成功", "data": {"Id": paper.Id, "Title": paper.Title}}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"新增失败：{str(e)}"}), 500


@research_paper_bp.route("/<int:paper_id>", methods=["GET"])
def get_paper(paper_id):
    try:
        with Session(engine) as db:
            paper = ResearchPaperService.get_paper_by_id(db, paper_id)
            if not paper:
                return jsonify({"code": 404, "msg": "论文不存在"}), 404
            return jsonify({"code": 200, "msg": "查询成功", "data": paper.to_dict()}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"查询失败：{str(e)}"}), 500


@research_paper_bp.route("/list", methods=["GET"])
def get_paper_list():
    try:
        with Session(engine) as db:
            page = int(request.args.get("pageNum", 1))
            page_size = int(request.args.get("pageSize", 10))
            title = request.args.get("Title", "")
            author = request.args.get("Author", "")
            journal = request.args.get("Journal", "")
            paper_type = request.args.get("Type", "")
            level = request.args.get("Level", "")

            papers, total = ResearchPaperService.get_all_papers(
                db, page, page_size, title, author, journal, paper_type, level
            )
            data_list = [p.to_dict() for p in papers]

            return jsonify({
                "code": 200, "msg": "查询成功",
                "data": {"data": data_list, "total": total, "pageNum": page, "pageSize": page_size}
            }), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"查询列表失败：{str(e)}"}), 500


@research_paper_bp.route("/update/<int:paper_id>", methods=["PUT"])
def update_paper(paper_id):
    try:
        with Session(engine) as db:
            data = request.json
            paper = ResearchPaperService.update_paper(db, paper_id, data)
            if not paper:
                return jsonify({"code": 404, "msg": "论文不存在"}), 404
            return jsonify({"code": 200, "msg": "更新成功", "data": {"Id": paper.Id}}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"更新失败：{str(e)}"}), 500


@research_paper_bp.route("/delete/<int:paper_id>", methods=["DELETE"])
def delete_paper(paper_id):
    try:
        with Session(engine) as db:
            success = ResearchPaperService.delete_paper(db, paper_id)
            if not success:
                return jsonify({"code": 404, "msg": "论文不存在"}), 404
            return jsonify({"code": 200, "msg": "删除成功"}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"删除失败：{str(e)}"}), 500


# 导出科研论文接口
@research_paper_bp.route("/export", methods=["GET"])
def export_paper():
    try:
        with Session(engine) as db:
            title = request.args.get("Title", "")
            author = request.args.get("Author", "")
            journal = request.args.get("Journal", "")
            paper_type = request.args.get("Type", "")
            level = request.args.get("Level", "")

            papers = ResearchPaperService.get_all_papers_for_export(
                db, title, author, journal, paper_type, level
            )

            wb = Workbook()
            ws = wb.active
            ws.title = "科研论文"

            header_font = Font(name="微软雅黑", size=11, bold=True, color="FFFFFF")
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            thin_border = Border(
                left=Side(style="thin"), right=Side(style="thin"),
                top=Side(style="thin"), bottom=Side(style="thin")
            )

            headers = ["ID", "论文标题", "作者", "论文类型", "论文编号", "发表时间",
                       "发表期刊", "所属机构", "论文等级", "创建人", "更新时间"]
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
                cell.border = thin_border

            for row_idx, p in enumerate(papers, 2):
                data_row = [
                    p.Id, p.Title or "", p.Author or "", p.Type or "",
                    p.Code or "",
                    p.PublishDate.strftime("%Y-%m-%d") if p.PublishDate else "",
                    p.Journal or "", p.Orgnization or "", p.Level or "",
                    p.CreateBy or "",
                    p.UpdateTime.strftime("%Y-%m-%d %H:%M:%S") if p.UpdateTime else ""
                ]
                for col, value in enumerate(data_row, 1):
                    cell = ws.cell(row=row_idx, column=col, value=value)
                    cell.border = thin_border
                    cell.alignment = Alignment(vertical="center")

            col_widths = [8, 35, 12, 12, 15, 12, 20, 15, 10, 12, 20]
            for col, width in enumerate(col_widths, 1):
                ws.column_dimensions[ws.cell(row=1, column=col).column_letter].width = width

            output = io.BytesIO()
            wb.save(output)
            output.seek(0)

            return send_file(
                output,
                mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                as_attachment=True,
                download_name=f"research_paper_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx"
            )
    except Exception as e:
        return jsonify({"code": 500, "msg": f"导出失败：{str(e)}"}), 500
