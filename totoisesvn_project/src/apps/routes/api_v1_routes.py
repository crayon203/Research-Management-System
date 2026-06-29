# 前端 API v1 路由（对应前端 /api/v1/* 请求）
from logging import getLogger
from flask import jsonify
from apps import DDetBlueprint
from db.services.sys_menus_service import SysMenusService

logger = getLogger(__name__)

api_v1_bp = DDetBlueprint('api_v1', __name__, url_prefix='/api/v1')


@api_v1_bp.route('/menuRole', methods=['GET'])
def get_menu_role():
    """
    获取前端动态路由菜单
    返回前端 backEndRouterConverter() 所需格式的菜单数组
    """
    try:
        menus = SysMenusService.get_all_menus()
        tree = SysMenusService.get_menus_tree(menus)
        return jsonify(tree)
    except Exception as e:
        logger.error(f"menuRole error: {e}", exc_info=True)
        return jsonify([])
