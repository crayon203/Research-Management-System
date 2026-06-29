from typing import Tuple, Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from db.models.research_achievement import ResearchAchievement
from db import engine


class ResearchAchievementService:

    @staticmethod
    def create_achievement(db: Session, data: dict) -> ResearchAchievement:
        achievement = ResearchAchievement(
            AchievementName=data.get("AchievementName"),
            AchievementType=data.get("AchievementType"),
            Level=data.get("Level"),
            AwardDate=data.get("AwardDate"),
            Organization=data.get("Organization"),
            Status=data.get("Status", "0"),
            Remark=data.get("Remark"),
            CreateBy=data.get("CreateBy"),
            CreateTime=datetime.now(),
            UpdateTime=datetime.now(),
        )
        db.add(achievement)
        db.commit()
        db.refresh(achievement)
        return achievement

    @staticmethod
    def get_achievement_by_id(db: Session, achievement_id: int) -> Optional[ResearchAchievement]:
        return db.query(ResearchAchievement).filter(
            ResearchAchievement.Id == achievement_id,
            ResearchAchievement.DeleteTime.is_(None)
        ).first()

    @staticmethod
    def get_all_achievements(db: Session, page: int = 1, page_size: int = 10,
                             name: str = "", status: str = "", achievement_type: str = "",
                             level: str = "", organization: str = "") -> Tuple[List[ResearchAchievement], int]:
        query = db.query(ResearchAchievement).filter(ResearchAchievement.DeleteTime.is_(None))
        if name:
            query = query.filter(ResearchAchievement.AchievementName.like(f"%{name}%"))
        if status:
            query = query.filter(ResearchAchievement.Status == status)
        if achievement_type:
            query = query.filter(ResearchAchievement.AchievementType.like(f"%{achievement_type}%"))
        if level:
            query = query.filter(ResearchAchievement.Level == level)
        if organization:
            query = query.filter(ResearchAchievement.Organization.like(f"%{organization}%"))
        total = query.count()
        achievements = query.order_by(ResearchAchievement.CreateTime.desc()).offset(
            (page - 1) * page_size).limit(page_size).all()
        return achievements, total

    @staticmethod
    def get_all_achievements_for_export(db: Session,
                                         name: str = "", status: str = "", achievement_type: str = "",
                                         level: str = "", organization: str = "") -> List[ResearchAchievement]:
        """查询所有业绩（不分页，用于导出）"""
        query = db.query(ResearchAchievement).filter(ResearchAchievement.DeleteTime.is_(None))
        if name:
            query = query.filter(ResearchAchievement.AchievementName.like(f"%{name}%"))
        if status:
            query = query.filter(ResearchAchievement.Status == status)
        if achievement_type:
            query = query.filter(ResearchAchievement.AchievementType.like(f"%{achievement_type}%"))
        if level:
            query = query.filter(ResearchAchievement.Level == level)
        if organization:
            query = query.filter(ResearchAchievement.Organization.like(f"%{organization}%"))
        return query.order_by(ResearchAchievement.CreateTime.desc()).all()

    @staticmethod
    def update_achievement(db: Session, achievement_id: int, data: dict) -> Optional[ResearchAchievement]:
        achievement = db.query(ResearchAchievement).filter(
            ResearchAchievement.Id == achievement_id,
            ResearchAchievement.DeleteTime.is_(None)
        ).first()
        if not achievement:
            return None
        for key, value in data.items():
            if hasattr(achievement, key) and key not in ["Id", "CreateTime", "DeleteTime"]:
                setattr(achievement, key, value)
        achievement.UpdateTime = datetime.now()
        db.commit()
        db.refresh(achievement)
        return achievement

    @staticmethod
    def delete_achievement(db: Session, achievement_id: int) -> bool:
        achievement = db.query(ResearchAchievement).filter(
            ResearchAchievement.Id == achievement_id,
            ResearchAchievement.DeleteTime.is_(None)
        ).first()
        if not achievement:
            return False
        achievement.DeleteTime = datetime.now()
        achievement.UpdateTime = datetime.now()
        db.commit()
        return True
