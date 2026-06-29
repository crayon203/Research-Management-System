# db/models/research_paper.py
from sqlalchemy import Column, Integer, String, DateTime, Date
from sqlalchemy.dialects.mysql import INTEGER
from db.models.base import Base
from datetime import datetime


class ResearchPaper(Base):
    __tablename__ = "research_paper"
    __table_args__ = {
        'mysql_charset': 'utf8mb3',
        'mysql_row_format': 'DYNAMIC'
    }

    Id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True, comment="主键ID")
    Title = Column(String(245), default=None, comment="论文标题")
    Author = Column(String(45), default=None, comment="作者")
    Type = Column(String(45), default=None, comment="论文类型")
    Code = Column(String(45), default=None, comment="论文编号")
    PublishDate = Column(Date, default=None, comment="发表时间")
    Journal = Column(String(45), default=None, comment="发表期刊")
    Orgnization = Column(String(45), default=None, comment="所属机构")
    Level = Column(String(45), default=None, comment="论文等级")
    CreateBy = Column(String(45), default=None, comment="创建人")
    UpdateBy = Column(String(45), default=None, comment="更新人")
    CreateTime = Column(DateTime, default=datetime.now, comment="创建时间")
    UpdateTime = Column(DateTime, default=datetime.now, comment="更新时间")
    DeleteTime = Column(DateTime, default=None, comment="删除时间")

    def __repr__(self):
        return f"<ResearchPaper(Id={self.Id}, Title={self.Title})>"
