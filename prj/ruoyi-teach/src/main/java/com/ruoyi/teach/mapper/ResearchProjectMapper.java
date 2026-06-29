package com.ruoyi.teach.mapper;

import com.ruoyi.teach.domain.entity.ResearchProject;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface ResearchProjectMapper {

    List<ResearchProject> findByConditions(
            @Param("prjName") String prjName,
            @Param("prjCode") String prjCode,
            @Param("manager") String manager,
            @Param("status") String status
    );

    ResearchProject findById(@Param("id") Long id);

    int addResearchProject(ResearchProject researchProject);

    int updateResearchProject(ResearchProject researchProject);

    int deleteResearchProject(@Param("id") Long id);
}
