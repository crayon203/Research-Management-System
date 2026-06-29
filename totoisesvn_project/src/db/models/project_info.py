# db/models/project_info.py
from sqlalchemy import Column, Integer, String, DateTime, Numeric, BigInteger
from sqlalchemy.dialects.mysql import INTEGER  # 适配MySQL的unsigned int
from db.models.base import Base
 # 继承项目公共基类（和sys_users.py保持一致）
from datetime import datetime

# 项目信息表实体类（对应数据库project_info表）
class ProjectInfo(Base):
    __tablename__ = "project_info"  # 必须和数据库表名完全一致
    __table_args__ = {
        'mysql_charset': 'utf8mb3',  # 匹配表的字符集
        'mysql_row_format': 'DYNAMIC'
    }

    # 字段定义：严格对应SQL中的字段名、类型、约束
    Id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True, comment="主键ID")
    PrjName = Column(String(45), default=None, comment="项目名称")
    PrjCode = Column(String(100), default=None, comment="项目编码")
    PrjType = Column(BigInteger, default=None, comment="项目类型")
    PrjStatus = Column(String(45), default=None, comment="项目状态")
    PrjDesc = Column(String(245), default=None, comment="项目描述")
    StartDate = Column(DateTime, default=None, comment="开始日期")
    EndDate = Column(DateTime, default=None, comment="结束日期")
    Manager = Column(String(45), default=None, comment="项目负责人")
    Money = Column(Numeric(10, 0), default=None, comment="项目金额")
    Remark = Column(String(245), default=None, comment="备注")
    CreateBy = Column(String(45), default=None, comment="创建人")
    UpdateBy = Column(String(45), default=None, comment="更新人")
    CreateTime = Column(DateTime, default=None, comment="创建时间")
    UpdateTime = Column(DateTime, default=None, comment="更新时间")
    DeleteTime = Column(DateTime, default=None, comment="删除时间")

    # 可选：添加__repr__方法，方便调试时查看数据
    def __repr__(self):
        return f"<ProjectInfo(Id={self.Id}, PrjName={self.PrjName}, PrjCode={self.PrjCode})>"