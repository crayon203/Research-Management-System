# routes/sys_dict_routes.py
from flask import request, jsonify
from apps import DDetBlueprint
from db.services.sys_dict_data_service import SysDictDataService

dict_bp = DDetBlueprint('sys_dict', __name__, url_prefix='/system/dict/data')


@dict_bp.route('/type', methods=['GET'])
def get_dicts_by_type():
    """根据字典类型获取字典数据（前端 getDicts 调用）"""
    dict_type = request.args.get('dictType', '')
    result = SysDictDataService.get_dicts(dict_type)
    return jsonify(result)


@dict_bp.route('/list', methods=['GET'])
def get_dict_data_list():
    """查询字典数据列表"""
    dict_type = request.args.get('dictType', '')
    dict_label = request.args.get('dictLabel', '')
    status = request.args.get('status', '')
    page_num = request.args.get('pageNum', 1, type=int)
    page_size = request.args.get('pageSize', 10, type=int)
    result = SysDictDataService.get_dict_data_page(dict_type, dict_label, status, page_num, page_size)
    return jsonify(result)
