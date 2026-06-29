package com.ruoyi.teach.service.impl;

import com.ruoyi.teach.domain.entity.ResearchProject;
import com.ruoyi.teach.mapper.ResearchProjectMapper;
import com.ruoyi.teach.service.IResearchProjectService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
@RequiredArgsConstructor
public class ResearchProjectServiceImpl implements IResearchProjectService {

    private final ResearchProjectMapper researchProjectMapper;

    @Override
    public List<ResearchProject> findByConditions(String prjName, String prjCode, String manager, String status, Integer pageNum, Integer pageSize) {
        if (pageNum == null || pageSize == null) {
            return Collections.emptyList();
        }
        return researchProjectMapper.findByConditions(prjName, prjCode, manager, status);
    }

    @Override
    public ResearchProject findById(Long id) {
        return researchProjectMapper.findById(id);
    }

    @Override
    public int addResearchProject(ResearchProject researchProject) {
        return researchProjectMapper.addResearchProject(researchProject);
    }

    @Override
    public int updateResearchProject(ResearchProject researchProject) {
        return researchProjectMapper.updateResearchProject(researchProject);
    }

    @Override
    public int deleteResearchProject(Long id) {
        return researchProjectMapper.deleteResearchProject(id);
    }
}
