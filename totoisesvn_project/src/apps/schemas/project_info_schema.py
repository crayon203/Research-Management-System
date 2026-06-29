from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional, List

# 1. 新增/更新项目的入参格式（前端传参）
class ProjectInfoCreateUpdate(BaseModel):
    PrjName: Optional[str] = Field(None, max_length=45, description="项目名称")
    PrjCode: Optional[str] = Field(None, max_length=100, description="项目编码")
    PrjType: Optional[int] = Field(None, description="项目类型")
    PrjStatus: Optional[str] = Field(None, max_length=45, description="项目状态")
    PrjDesc: Optional[str] = Field(None, max_length=245, description="项目描述")
    StartDate: Optional[datetime] = Field(None, description="开始日期")
    EndDate: Optional[datetime] = Field(None, description="结束日期")
    Manager: Optional[str] = Field(None, max_length=45, description="项目负责人")
    Money: Optional[int] = Field(None, description="项目金额")
    Remark: Optional[str] = Field(None, max_length=245, description="备注")
    CreateBy: Optional[str] = Field(None, max_length=45, description="创建人")
    UpdateBy: Optional[str] = Field(None, max_length=45, description="更新人")

# 2. 项目信息返回格式（接口出参）
class ProjectInfoResponse(BaseModel):
    Id: int = Field(description="主键ID")
    PrjName: Optional[str] = Field(None, description="项目名称")
    PrjCode: Optional[str] = Field(None, description="项目编码")
    PrjType: Optional[int] = Field(None, description="项目类型")
    PrjStatus: Optional[str] = Field(None, description="项目状态")
    PrjDesc: Optional[str] = Field(None, description="项目描述")
    StartDate: Optional[datetime] = Field(None, description="开始日期")
    EndDate: Optional[datetime] = Field(None, description="结束日期")
    Manager: Optional[str] = Field(None, description="项目负责人")
    Money: Optional[int] = Field(None, description="项目金额")
    Remark: Optional[str] = Field(None, description="备注")
    CreateBy: Optional[str] = Field(None, description="创建人")
    UpdateBy: Optional[str] = Field(None, description="更新人")
    CreateTime: Optional[datetime] = Field(None, description="创建时间")
    UpdateTime: Optional[datetime] = Field(None, description="更新时间")

    # 兼容SQLAlchemy模型转Pydantic模型
    class Config:
        orm_mode = True

# 3. 分页返回格式
class ProjectInfoPageResponse(BaseModel):
    total: int = Field(description="总条数")
    page: int = Field(description="当前页码")
    page_size: int = Field(description="每页条数")
    data: List[ProjectInfoResponse] = Field(description="项目列表")