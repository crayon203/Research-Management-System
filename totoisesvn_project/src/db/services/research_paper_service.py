from typing import Tuple, Optional, List
from datetime import datetime
from sqlalchemy.orm import Session
from db.models.research_paper import ResearchPaper
from db import engine


class ResearchPaperService:

    @staticmethod
    def create_paper(db: Session, data: dict) -> ResearchPaper:
        paper = ResearchPaper(
            Title=data.get("Title"),
            Author=data.get("Author"),
            Type=data.get("Type"),
            Code=data.get("Code"),
            PublishDate=data.get("PublishDate"),
            Journal=data.get("Journal"),
            Orgnization=data.get("Orgnization"),
            Level=data.get("Level"),
            CreateBy=data.get("CreateBy"),
            CreateTime=datetime.now(),
            UpdateTime=datetime.now(),
        )
        db.add(paper)
        db.commit()
        db.refresh(paper)
        return paper

    @staticmethod
    def get_paper_by_id(db: Session, paper_id: int) -> Optional[ResearchPaper]:
        return db.query(ResearchPaper).filter(
            ResearchPaper.Id == paper_id,
            ResearchPaper.DeleteTime.is_(None)
        ).first()

    @staticmethod
    def get_all_papers(db: Session, page: int = 1, page_size: int = 10,
                       title: str = "", author: str = "", journal: str = "",
                       paper_type: str = "", level: str = "") -> Tuple[List[ResearchPaper], int]:
        query = db.query(ResearchPaper).filter(ResearchPaper.DeleteTime.is_(None))
        if title:
            query = query.filter(ResearchPaper.Title.like(f"%{title}%"))
        if author:
            query = query.filter(ResearchPaper.Author.like(f"%{author}%"))
        if journal:
            query = query.filter(ResearchPaper.Journal.like(f"%{journal}%"))
        if paper_type:
            query = query.filter(ResearchPaper.Type == paper_type)
        if level:
            query = query.filter(ResearchPaper.Level == level)
        total = query.count()
        papers = query.order_by(ResearchPaper.CreateTime.desc()).offset(
            (page - 1) * page_size).limit(page_size).all()
        return papers, total

    @staticmethod
    def get_all_papers_for_export(db: Session,
                                   title: str = "", author: str = "", journal: str = "",
                                   paper_type: str = "", level: str = "") -> List[ResearchPaper]:
        """查询所有论文（不分页，用于导出）"""
        query = db.query(ResearchPaper).filter(ResearchPaper.DeleteTime.is_(None))
        if title:
            query = query.filter(ResearchPaper.Title.like(f"%{title}%"))
        if author:
            query = query.filter(ResearchPaper.Author.like(f"%{author}%"))
        if journal:
            query = query.filter(ResearchPaper.Journal.like(f"%{journal}%"))
        if paper_type:
            query = query.filter(ResearchPaper.Type == paper_type)
        if level:
            query = query.filter(ResearchPaper.Level == level)
        return query.order_by(ResearchPaper.CreateTime.desc()).all()

    @staticmethod
    def update_paper(db: Session, paper_id: int, data: dict) -> Optional[ResearchPaper]:
        paper = db.query(ResearchPaper).filter(
            ResearchPaper.Id == paper_id,
            ResearchPaper.DeleteTime.is_(None)
        ).first()
        if not paper:
            return None
        for key, value in data.items():
            if hasattr(paper, key) and key not in ["Id", "CreateTime", "DeleteTime"]:
                setattr(paper, key, value)
        paper.UpdateTime = datetime.now()
        db.commit()
        db.refresh(paper)
        return paper

    @staticmethod
    def delete_paper(db: Session, paper_id: int) -> bool:
        paper = db.query(ResearchPaper).filter(
            ResearchPaper.Id == paper_id,
            ResearchPaper.DeleteTime.is_(None)
        ).first()
        if not paper:
            return False
        paper.DeleteTime = datetime.now()
        paper.UpdateTime = datetime.now()
        db.commit()
        return True
