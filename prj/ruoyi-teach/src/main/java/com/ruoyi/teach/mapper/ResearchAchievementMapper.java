package com.ruoyi.teach.mapper;

import com.ruoyi.teach.domain.entity.ResearchAchievement;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface ResearchAchievementMapper {

    List<ResearchAchievement> findByConditions(
            @Param("achievementName") String achievementName,
            @Param("achievementType") String achievementType,
            @Param("level") String level,
            @Param("organization") String organization,
            @Param("status") String status
    );

    ResearchAchievement findById(@Param("id") Long id);

    int addResearchAchievement(ResearchAchievement researchAchievement);

    int updateResearchAchievement(ResearchAchievement researchAchievement);

    int deleteResearchAchievement(@Param("id") Long id);
}
