import io
from flask import request, jsonify, send_file
from apps import DDetBlueprint
from db.services.project_info_service import ProjectInfoService
from db import engine
from sqlalchemy.orm import Session
from openpyxl import Workbook
from openpyxl.styles import Font, Alignment, Border, Side, PatternFill
from datetime import datetime

# 创建蓝图（接口路由分组）— 使用 DDetBlueprint 自动注册到主应用
project_info_bp = DDetBlueprint("project_info", __name__, url_prefix="/research/projectinfo")


# 1. 新增项目接口
@project_info_bp.route("/create", methods=["POST"])
def create_project():
    try:
        # 用项目标准方式获取数据库会话
        with Session(engine) as db:
            data = request.json
            # 调用service新增
            project = ProjectInfoService.create_project(db, data)
            return jsonify({
                "code": 200,
                "msg": "新增成功",
                "data": {
                    "Id": project.Id,
                    "PrjName": project.PrjName,
                    "PrjCode": project.PrjCode
                }
            }), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"新增失败：{str(e)}"}), 500


# 2. 根据ID查询项目接口
@project_info_bp.route("/<int:project_id>", methods=["GET"])
def get_project(project_id):
    try:
        # 用项目标准方式获取数据库会话
        with Session(engine) as db:
            project = ProjectInfoService.get_project_by_id(db, project_id)
            if not project:
                return jsonify({"code": 404, "msg": "项目不存在"}), 404

            return jsonify({
                "code": 200,
                "msg": "查询成功",
                "data": {
                    "Id": project.Id,
                    "PrjName": project.PrjName,
                    "PrjCode": project.PrjCode,
                    "PrjType": project.PrjType,
                    "PrjStatus": project.PrjStatus,
                    "PrjDesc": project.PrjDesc,
                    "StartDate": project.StartDate.strftime("%Y-%m-%d %H:%M:%S") if project.StartDate else None,
                    "EndDate": project.EndDate.strftime("%Y-%m-%d %H:%M:%S") if project.EndDate else None,
                    "Manager": project.Manager,
                    "Money": float(project.Money) if project.Money else None,
                    "Remark": project.Remark,
                    "CreateBy": project.CreateBy,
                    "UpdateBy": project.UpdateBy,
                    "CreateTime": project.CreateTime.strftime("%Y-%m-%d %H:%M:%S") if project.CreateTime else None,
                    "UpdateTime": project.UpdateTime.strftime("%Y-%m-%d %H:%M:%S") if project.UpdateTime else None
                }
            }), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"查询失败：{str(e)}"}), 500


# 3. 分页查询所有项目接口
@project_info_bp.route("/list", methods=["GET"])
def get_project_list():
    try:
        with Session(engine) as db:
            page = int(request.args.get("pageNum", 1))
            page_size = int(request.args.get("pageSize", 10))
            prj_name = request.args.get("PrjName", "")
            prj_code = request.args.get("PrjCode", "")
            status = request.args.get("Status", "")
            manager = request.args.get("Manager", "")
            prj_type = request.args.get("PrjType", "")

            projects, total = ProjectInfoService.get_all_projects(
                db, page, page_size, prj_name, prj_code, status, manager, prj_type
            )
            data_list = [p.to_dict() for p in projects]

            return jsonify({
                "code": 200,
                "msg": "查询成功",
                "data": {
                    "data": data_list,
                    "total": total,
                    "pageNum": page,
                    "pageSize": page_size
                }
            }), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"查询列表失败：{str(e)}"}), 500


# 4. 更新项目接口
@project_info_bp.route("/update/<int:project_id>", methods=["PUT"])
def update_project(project_id):
    try:
        # 用项目标准方式获取数据库会话
        with Session(engine) as db:
            data = request.json
            project = ProjectInfoService.update_project(db, project_id, data)

            if not project:
                return jsonify({"code": 404, "msg": "项目不存在"}), 404

            return jsonify({
                "code": 200,
                "msg": "更新成功",
                "data": {"Id": project.Id}
            }), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"更新失败：{str(e)}"}), 500


# 5. 删除项目接口
@project_info_bp.route("/delete/<int:project_id>", methods=["DELETE"])
def delete_project(project_id):
    try:
        # 用项目标准方式获取数据库会话
        with Session(engine) as db:
            success = ProjectInfoService.delete_project(db, project_id)
            if not success:
                return jsonify({"code": 404, "msg": "项目不存在"}), 404

            return jsonify({"code": 200, "msg": "删除成功"}), 200
    except Exception as e:
        return jsonify({"code": 500, "msg": f"删除失败：{str(e)}"}), 500


# 6. 导出科研项目接口
@project_info_bp.route("/export", methods=["GET"])
def export_project():
    try:
        with Session(engine) as db:
            prj_name = request.args.get("PrjName", "")
            prj_code = request.args.get("PrjCode", "")
            status = request.args.get("Status", "")
            manager = request.args.get("Manager", "")
            prj_type = request.args.get("PrjType", "")

            projects = ProjectInfoService.get_all_projects_for_export(
                db, prj_name, prj_code, status, manager, prj_type
            )

            # 创建 Excel 工作簿
            wb = Workbook()
            ws = wb.active
            ws.title = "科研项目"

            # 表头样式
            header_font = Font(name="微软雅黑", size=11, bold=True, color="FFFFFF")
            header_fill = PatternFill(start_color="4472C4", end_color="4472C4", fill_type="solid")
            header_alignment = Alignment(horizontal="center", vertical="center")
            thin_border = Border(
                left=Side(style="thin"), right=Side(style="thin"),
                top=Side(style="thin"), bottom=Side(style="thin")
            )

            # 表头
            headers = ["ID", "项目名称", "项目编号", "项目类型", "项目状态", "项目描述",
                       "开始日期", "结束日期", "负责人", "项目金额", "备注",
                       "创建人", "更新时间"]
            for col, header in enumerate(headers, 1):
                cell = ws.cell(row=1, column=col, value=header)
                cell.font = header_font
                cell.fill = header_fill
                cell.alignment = header_alignment
                cell.border = thin_border

            # 数据行
            for row_idx, p in enumerate(projects, 2):
                data_row = [
                    p.Id,
                    p.PrjName or "",
                    p.PrjCode or "",
                    p.PrjType or "",
                    "正常" if p.PrjStatus == "0" else "停用",
                    p.PrjDesc or "",
                    p.StartDate.strftime("%Y-%m-%d") if p.StartDate else "",
                    p.EndDate.strftime("%Y-%m-%d") if p.EndDate else "",
                    p.Manager or "",
                    float(p.Money) if p.Money else "",
                    p.Remark or "",
                    p.CreateBy or "",
                    p.UpdateTime.strftime("%Y-%m-%d %H:%M:%S") if p.UpdateTime else ""
                ]
                for col, value in enumerate(data_row, 1):
                    cell = ws.cell(row=row_idx, column=col, value=value)
                    cell.border = thin_border
                    cell.alignment = Alignment(vertical="center")

            # 调整列宽
            col_widths = [8, 30, 20, 12, 10, 30, 12, 12, 12, 12, 20, 12, 20]
            for col, width in enumerate(col_widths, 1):
                ws.column_dimensions[ws.cell(row=1, column=col).column_letter].width = width

            # 写入 BytesIO
            output = io.BytesIO()
            wb.save(output)
            output.seek(0)

            return send_file(
                output,
                mimetype="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                as_attachment=True,
                download_name=f"research_project_{datetime.now().strftime('%Y%m%d%H%M%S')}.xlsx"
            )
    except Exception as e:
        return jsonify({"code": 500, "msg": f"导出失败：{str(e)}"}), 500