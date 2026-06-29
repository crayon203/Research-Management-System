# db/models/research_achievement.py
from sqlalchemy import Column, Integer, String, DateTime, Numeric, Text
from sqlalchemy.dialects.mysql import INTEGER
from db.models.base import Base
from datetime import datetime


class ResearchAchievement(Base):
    __tablename__ = "research_achievement"
    __table_args__ = {
        'mysql_charset': 'utf8mb3',
        'mysql_row_format': 'DYNAMIC'
    }

    Id = Column(INTEGER(unsigned=True), primary_key=True, autoincrement=True, comment="主键ID")
    AchievementName = Column(String(200), default=None, comment="业绩名称")
    AchievementType = Column(String(45), default=None, comment="业绩类型")
    Level = Column(String(45), default=None, comment="业绩等级")
    AwardDate = Column(DateTime, default=None, comment="获奖日期")
    Organization = Column(String(200), default=None, comment="颁发机构")
    Status = Column(String(45), default="0", comment="状态")
    Remark = Column(Text, default=None, comment="备注")
    CreateBy = Column(String(45), default=None, comment="创建人")
    UpdateBy = Column(String(45), default=None, comment="更新人")
    CreateTime = Column(DateTime, default=datetime.now, comment="创建时间")
    UpdateTime = Column(DateTime, default=datetime.now, comment="更新时间")
    DeleteTime = Column(DateTime, default=None, comment="删除时间")

    def __repr__(self):
        return f"<ResearchAchievement(Id={self.Id}, AchievementName={self.AchievementName})>"
