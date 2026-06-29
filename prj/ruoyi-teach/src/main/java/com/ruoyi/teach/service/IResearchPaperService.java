package com.ruoyi.teach.service;

import com.ruoyi.teach.domain.entity.ResearchPaper;

import java.util.List;

public interface IResearchPaperService {

    List<ResearchPaper> findByConditions(
            String title,
            String author,
            String journal,
            String type,
            String level,
            Integer pageNum,
            Integer pageSize
    );

    ResearchPaper findById(Long id);

    int addResearchPaper(ResearchPaper researchPaper);

    int updateResearchPaper(ResearchPaper researchPaper);

    int deleteResearchPaper(Long id);
}
