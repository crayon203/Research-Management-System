package com.ruoyi.teach.service;

import com.ruoyi.teach.domain.entity.ResearchAchievement;

import java.util.List;

public interface IResearchAchievementService {

    List<ResearchAchievement> findByConditions(
            String achievementName,
            String achievementType,
            String level,
            String organization,
            String status,
            Integer pageNum,
            Integer pageSize
    );

    ResearchAchievement findById(Long id);

    int addResearchAchievement(ResearchAchievement researchAchievement);

    int updateResearchAchievement(ResearchAchievement researchAchievement);

    int deleteResearchAchievement(Long id);
}
