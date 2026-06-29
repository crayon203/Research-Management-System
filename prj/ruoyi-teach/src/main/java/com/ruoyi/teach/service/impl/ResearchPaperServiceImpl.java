package com.ruoyi.teach.service.impl;

import com.ruoyi.teach.domain.entity.ResearchPaper;
import com.ruoyi.teach.mapper.ResearchPaperMapper;
import com.ruoyi.teach.service.IResearchPaperService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
@RequiredArgsConstructor
public class ResearchPaperServiceImpl implements IResearchPaperService {

    private final ResearchPaperMapper researchPaperMapper;

    @Override
    public List<ResearchPaper> findByConditions(String title, String author, String journal, String type, String level, Integer pageNum, Integer pageSize) {
        if (pageNum == null || pageSize == null) {
            return Collections.emptyList();
        }
        return researchPaperMapper.findByConditions(title, author, journal, type, level);
    }

    @Override
    public ResearchPaper findById(Long id) {
        return researchPaperMapper.findById(id);
    }

    @Override
    public int addResearchPaper(ResearchPaper researchPaper) {
        return researchPaperMapper.addResearchPaper(researchPaper);
    }

    @Override
    public int updateResearchPaper(ResearchPaper researchPaper) {
        return researchPaperMapper.updateResearchPaper(researchPaper);
    }

    @Override
    public int deleteResearchPaper(Long id) {
        return researchPaperMapper.deleteResearchPaper(id);
    }
}
