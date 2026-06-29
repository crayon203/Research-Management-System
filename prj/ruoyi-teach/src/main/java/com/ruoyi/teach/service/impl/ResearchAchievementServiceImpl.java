package com.ruoyi.teach.service.impl;

import com.ruoyi.teach.domain.entity.ResearchAchievement;
import com.ruoyi.teach.mapper.ResearchAchievementMapper;
import com.ruoyi.teach.service.IResearchAchievementService;
import lombok.RequiredArgsConstructor;
import org.springframework.stereotype.Service;

import java.util.Collections;
import java.util.List;

@Service
@RequiredArgsConstructor
public class ResearchAchievementServiceImpl implements IResearchAchievementService {

    private final ResearchAchievementMapper researchAchievementMapper;

    @Override
    public List<ResearchAchievement> findByConditions(String achievementName, String achievementType, String level, String organization, String status, Integer pageNum, Integer pageSize) {
        if (pageNum == null || pageSize == null) {
            return Collections.emptyList();
        }
        return researchAchievementMapper.findByConditions(achievementName, achievementType, level, organization, status);
    }

    @Override
    public ResearchAchievement findById(Long id) {
        return researchAchievementMapper.findById(id);
    }

    @Override
    public int addResearchAchievement(ResearchAchievement researchAchievement) {
        return researchAchievementMapper.addResearchAchievement(researchAchievement);
    }

    @Override
    public int updateResearchAchievement(ResearchAchievement researchAchievement) {
        return researchAchievementMapper.updateResearchAchievement(researchAchievement);
    }

    @Override
    public int deleteResearchAchievement(Long id) {
        return researchAchievementMapper.deleteResearchAchievement(id);
    }
}
