from typing import List
from sqlalchemy.orm import Session
from db.models.project_info import ProjectInfo
from datetime import datetime


# 项目信息服务类（封装增删改查）
class ProjectInfoService:
    # 1. 新增项目
    @staticmethod
    def create_project(db: Session, project_data: dict) -> ProjectInfo:
        """
        新增项目信息
        :param db: 数据库会话
        :param project_data: 项目数据字典
        :return: 新增的项目对象
        """
        new_project = ProjectInfo(
            PrjName=project_data.get("PrjName"),
            PrjCode=project_data.get("PrjCode"),
            PrjType=project_data.get("PrjType"),
            PrjStatus=project_data.get("PrjStatus"),
            PrjDesc=project_data.get("PrjDesc"),
            StartDate=project_data.get("StartDate"),
            EndDate=project_data.get("EndDate"),
            Manager=project_data.get("Manager"),
            Money=project_data.get("Money"),
            Remark=project_data.get("Remark"),
            CreateBy=project_data.get("CreateBy"),
            UpdateBy=project_data.get("UpdateBy"),
            CreateTime=datetime.now(),
            UpdateTime=datetime.now()
        )
        db.add(new_project)
        db.commit()
        db.refresh(new_project)
        return new_project

    # 2. 根据ID查询项目
    @staticmethod
    def get_project_by_id(db: Session, project_id: int) -> ProjectInfo:
        """
        根据ID查询项目
        :param db: 数据库会话
        :param project_id: 项目ID
        :return: 项目对象（None表示不存在）
        """
        return db.query(ProjectInfo).filter(ProjectInfo.Id == project_id, ProjectInfo.DeleteTime.is_(None)).first()

    # 3. 查询所有项目（分页，支持筛选）
    @staticmethod
    def get_all_projects(db: Session, page: int = 1, page_size: int = 10,
                         prj_name: str = "", prj_code: str = "", status: str = "",
                         manager: str = "", prj_type: str = "") -> tuple:
        """
        分页查询所有未删除的项目
        :param db: 数据库会话
        :param page: 页码
        :param page_size: 每页条数
        :param prj_name: 项目名称（模糊查询）
        :param prj_code: 项目编号（模糊查询）
        :param status: 状态
        :param manager: 负责人（模糊查询）
        :param prj_type: 项目类型
        :return: (项目列表, 总条数)
        """
        query = db.query(ProjectInfo).filter(ProjectInfo.DeleteTime.is_(None))
        if prj_name:
            query = query.filter(ProjectInfo.PrjName.like(f"%{prj_name}%"))
        if prj_code:
            query = query.filter(ProjectInfo.PrjCode.like(f"%{prj_code}%"))
        if status:
            query = query.filter(ProjectInfo.PrjStatus == status)
        if manager:
            query = query.filter(ProjectInfo.Manager.like(f"%{manager}%"))
        if prj_type:
            query = query.filter(ProjectInfo.PrjType == prj_type)
        total = query.count()
        projects = query.offset((page - 1) * page_size).limit(page_size).all()
        return projects, total

    # 6. 查询所有项目（不分页，用于导出）
    @staticmethod
    def get_all_projects_for_export(db: Session,
                                     prj_name: str = "", prj_code: str = "", status: str = "",
                                     manager: str = "", prj_type: str = "") -> List[ProjectInfo]:
        """
        查询所有未删除的项目（不分页，用于导出）
        """
        query = db.query(ProjectInfo).filter(ProjectInfo.DeleteTime.is_(None))
        if prj_name:
            query = query.filter(ProjectInfo.PrjName.like(f"%{prj_name}%"))
        if prj_code:
            query = query.filter(ProjectInfo.PrjCode.like(f"%{prj_code}%"))
        if status:
            query = query.filter(ProjectInfo.PrjStatus == status)
        if manager:
            query = query.filter(ProjectInfo.Manager.like(f"%{manager}%"))
        if prj_type:
            query = query.filter(ProjectInfo.PrjType == prj_type)
        return query.order_by(ProjectInfo.CreateTime.desc()).all()

    # 4. 更新项目
    @staticmethod
    def update_project(db: Session, project_id: int, update_data: dict) -> ProjectInfo:
        """
        更新项目信息
        :param db: 数据库会话
        :param project_id: 项目ID
        :param update_data: 要更新的字段字典
        :return: 更新后的项目对象
        """
        project = db.query(ProjectInfo).filter(ProjectInfo.Id == project_id, ProjectInfo.DeleteTime.is_(None)).first()
        if not project:
            return None

        # 批量更新字段
        for key, value in update_data.items():
            if hasattr(project, key) and key not in ["Id", "CreateTime", "DeleteTime"]:
                setattr(project, key, value)

        project.UpdateTime = datetime.now()
        db.commit()
        db.refresh(project)
        return project

    # 5. 软删除项目
    @staticmethod
    def delete_project(db: Session, project_id: int) -> bool:
        """
        软删除项目（设置DeleteTime）
        :param db: 数据库会话
        :param project_id: 项目ID
        :return: 是否删除成功
        """
        project = db.query(ProjectInfo).filter(ProjectInfo.Id == project_id, ProjectInfo.DeleteTime.is_(None)).first()
        if not project:
            return False

        project.DeleteTime = datetime.now()
        project.UpdateTime = datetime.now()
        db.commit()
        return True