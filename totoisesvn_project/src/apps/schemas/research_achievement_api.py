import io
from flask import request, jsonify, send_file
from apps import DDetBlueprint
from db.services.research_achievement_service import ResearchAchievementService
from db import engine
from sqlalchemy.orm import Session
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from datetime import datetime

research_achievement_bp = DDetBlueprint("research_achievement", __name__, url_prefix="/research/achievementinfo")


@research_achievement_bp.route("/create", methods=["POST"])
def create_achievement():
    try:
        with Session(engine) as db:
            data = request.json
            achievement = ResearchAchievementService.create_achievement(db, data)
            return jsonify({"code": 200, "msg": "新增成功", "data": {"Id": achievement.Id, "AchievementName": achievement.AchievementName}}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"新增失败：{str(e)}"}), 500


@research_achievement_bp.route("/<int:achievement_id>", methods=["GET"])
def get_achievement(achievement_id):
    try:
        with Session(engine) as db:
            achievement = ResearchAchievementService.get_achievement_by_id(db, achievement_id)
            if not achievement:
                return jsonify({"code": 404, "msg": "业绩不存在"}), 404
            return jsonify({"code": 200, "msg": "查询成功", "data": achievement.to_dict()}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"查询失败：{str(e)}"}), 500


@research_achievement_bp.route("/list", methods=["GET"])
def get_achievement_list():
    try:
        with Session(engine) as db:
            page = int(request.args.get("pageNum", 1))
            page_size = int(request.args.get("pageSize", 10))
            name = request.args.get("AchievementName", "")
            status = request.args.get("Status", "")
            achievement_type = request.args.get("AchievementType", "")
            level = request.args.get("Level", "")
            organization = request.args.get("Organization", "")

            achievements, total = ResearchAchievementService.get_all_achievements(
                db, page, page_size, name, status, achievement_type, level, organization
            )
            data_list = [a.to_dict() for a in achievements]

            return jsonify({
                "code": 200, "msg": "查询成功",
                "data": {"data": data_list, "total": total, "pageNum": page, "pageSize": page_size}
            }), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"查询列表失败：{str(e)}"}), 500


@research_achievement_bp.route("/update/<int:achievement_id>", methods=["PUT"])
def update_achievement(achievement_id):
    try:
        with Session(engine) as db:
            data = request.json
            achievement = ResearchAchievementService.update_achievement(db, achievement_id, data)
            if not achievement:
                return jsonify({"code": 404, "msg": "业绩不存在"}), 404
            return jsonify({"code": 200, "msg": "更新成功", "data": {"Id": achievement.Id}}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"更新失败：{str(e)}"}), 500


@research_achievement_bp.route("/delete/<int:achievement_id>", methods=["DELETE"])
def delete_achievement(achievement_id):
    try:
        with Session(engine) as db:
            success = ResearchAchievementService.delete_achievement(db, achievement_id)
            if not success:
                return jsonify({"code": 404, "msg": "业绩不存在"}), 404
            return jsonify({"code": 200, "msg": "删除成功"}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"删除失败：{str(e)}"}), 500


# 导出科研业绩接口
@research_achievement_bp.route("/export", methods=["GET"])
def export_achievement():
    try:
        with Session(engine) as db:
            name = request.args.get("AchievementName", "")
            status = request.args.get("Status", "")
            achievement_type = request.args.get("AchievementType", "")
            level = request.args.get("Level", "")
            organization = request.args.get("Organization", "")

            achievements = ResearchAchievementService.get_all_achievements_for_export(
                db, name, status, achievement_type, level, organization
            )

            wb = Workbook()
            ws = wb.active
            ws.title = "科研业绩"

            header_font = Font(name="微软雅黑", size=11, bold=True, color="FFFFFF")
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            thin_border = Border(
                left=Side(style="thin"), right=Side(style="thin"),
                top=Side(style="thin"), bottom=Side(style="thin")
            )

            headers = ["ID", "业绩名称", "业绩类型", "业绩等级", "获奖日期",
                       "颁发机构", "状态", "备注", "创建人", "更新时间"]
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
                cell.border = thin_border

            for row_idx, a in enumerate(achievements, 2):
                data_row = [
                    a.Id, a.AchievementName or "", a.AchievementType or "",
                    a.Level or "",
                    a.AwardDate.strftime("%Y-%m-%d") if a.AwardDate else "",
                    a.Organization or "",
                    "正常" if a.Status == "0" else "停用",
                    a.Remark or "", a.CreateBy or "",
                    a.UpdateTime.strftime("%Y-%m-%d %H:%M:%S") if a.UpdateTime else ""
                ]
                for col, value in enumerate(data_row, 1):
                    cell = ws.cell(row=row_idx, column=col, value=value)
                    cell.border = thin_border
                    cell.alignment = Alignment(vertical="center")

            col_widths = [8, 30, 15, 10, 12, 25, 10, 25, 12, 20]
            for col, width in enumerate(col_widths, 1):
                ws.column_dimensions[ws.cell(row=1, column=col).column_letter].width = width

            output = io.BytesIO()
            wb.save(output)
            output.seek(0)

            return send_file(
                output,
                mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                as_attachment=True,
                download_name=f"research_achievement_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx"
            )
    except Exception as e:
        return jsonify({"code": 500, "msg": f"导出失败：{str(e)}"}), 500
