package com.ruoyi.teach.mapper;

import com.ruoyi.teach.domain.entity.ResearchPaper;
import org.apache.ibatis.annotations.Mapper;
import org.apache.ibatis.annotations.Param;

import java.util.List;

@Mapper
public interface ResearchPaperMapper {

    List<ResearchPaper> findByConditions(
            @Param("title") String title,
            @Param("author") String author,
            @Param("journal") String journal,
            @Param("type") String type,
            @Param("level") String level
    );

    ResearchPaper findById(@Param("id") Long id);

    int addResearchPaper(ResearchPaper researchPaper);

    int updateResearchPaper(ResearchPaper researchPaper);

    int deleteResearchPaper(@Param("id") Long id);
}
