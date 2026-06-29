"""
本模块用于初始化 flask 应用程序实例。
"""

from flask import Flask, Blueprint
from flask_cors import CORS
from pydantic_core import ValidationError
from sqlalchemy.exc import SQLAlchemyError
from pymysql.err import Error as PyMysqlException
from logging import getLogger
import werkzeug.serving
import os

logger = getLogger(__name__)

werkzeug.serving.BaseWSGIServer.allow_reuse_address = False

_ddet_app = Flask('ddet-app')

# ========== 安全与跨域配置 ==========
_ddet_app.config['SECRET_KEY'] = os.environ.get('FLASK_SECRET_KEY', 'your-secret-key-here-change-in-production')

# CORS 跨域支持（允许前端跨域请求携带 Cookie）
CORS(_ddet_app, supports_credentials=True, origins=[
    'http://localhost:7789',
    'http://127.0.0.1:7789',
    'https://www.gdjtypt.com',
    'https://www.zhjtypt.com',
])

# Session Cookie 配置（跨域携带 Cookie 的必要设置）
# 注意：SameSite=None 必须搭配 Secure=True，否则现代浏览器会拒绝 Cookie
# - 开发环境（HTTP）：建议使用 SameSite='Lax'，前后端同源或通过代理转发
# - 生产环境（HTTPS）：使用 SameSite='None' + Secure=True
_ddet_app.config['SESSION_COOKIE_SAMESITE'] = 'Lax'   # HTTP 开发环境用 Lax；HTTPS 生产环境改为 'None'
_ddet_app.config['SESSION_COOKIE_SECURE'] = False      # HTTP 用 False；HTTPS 生产环境改为 True
_ddet_app.config['SESSION_COOKIE_HTTPONLY'] = True     # 防止 JS 读取 Cookie
_ddet_app.config['SESSION_COOKIE_PATH'] = '/'

_blueprints: list[Blueprint] = []

def get_app() -> Flask:
    """获取并返回配置好的 Flask 应用实例"""
    from apps.schemas.common import CommonResponse  # 延迟导入避免循环引用

    for bp in _blueprints:
        _ddet_app.register_blueprint(bp)
    _blueprints.clear()

    @_ddet_app.errorhandler(ValidationError)
    def handle_validation_error(e: ValidationError):
        logger.exception("Validation error")
        return CommonResponse.fail(message=str(*e.errors())), 400

    @_ddet_app.errorhandler(SQLAlchemyError)
    def handle_sqlalchemy_error(e: SQLAlchemyError):
        logger.exception("Database error")
        return CommonResponse.fail(500, message="数据库操作失败: " + str(*e.args)), 500

    @_ddet_app.errorhandler(PyMysqlException)
    def handle_pymysql_error(e: PyMysqlException):
        logger.exception("MySQL error")
        return CommonResponse.fail(500, message="MySQL操作失败: " + str(*e.args)), 500

    # 404 处理
    @_ddet_app.errorhandler(404)
    def handle_not_found(e):
        return CommonResponse.fail(404, message="请求的资源不存在"), 404

    # 全局异常处理
    @_ddet_app.errorhandler(Exception)
    def handle_global_exception(e):
        logger.exception("Global error")
        return CommonResponse.fail(500, message=str(e)), 500

    return _ddet_app

class DDetBlueprint(Blueprint):
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        _blueprints.append(self)


## 在此处导入所有定义的蓝图 ##
from apps.routes.sys_users_routes import *
from apps.routes.sys_depts_routes import *
from apps.routes.sys_menus_routes import *
from apps.routes.sys_posts_routes import *
from apps.routes.falldown_device_routes import *
from apps.routes.sys_dict_routes import *  # 字典数据接口（getDicts 等）
from apps.routes.api_v1_routes import *  # 前端 API v1 路由（menuRole 等）
from apps.schemas.project_info_api import project_info_bp  # 项目信息接口（DDetBlueprint 自动注册）
from apps.schemas.research_paper_api import research_paper_bp  # 科研论文接口
from apps.schemas.research_achievement_api import research_achievement_bp  # 科研业绩接口
