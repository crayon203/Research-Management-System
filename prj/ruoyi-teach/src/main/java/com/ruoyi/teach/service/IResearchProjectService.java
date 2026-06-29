package com.ruoyi.teach.service;

import com.ruoyi.teach.domain.entity.ResearchProject;

import java.util.List;

public interface IResearchProjectService {

    List<ResearchProject> findByConditions(
            String prjName,
            String prjCode,
            String manager,
            String status,
            Integer pageNum,
            Integer pageSize
    );

    ResearchProject findById(Long id);

    int addResearchProject(ResearchProject researchProject);

    int updateResearchProject(ResearchProject researchProject);

    int deleteResearchProject(Long id);
}
