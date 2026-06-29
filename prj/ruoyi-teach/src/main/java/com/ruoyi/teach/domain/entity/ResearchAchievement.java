package com.ruoyi.teach.domain.entity;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.Data;

import java.io.Serializable;
import java.util.Date;

@Data
public class ResearchAchievement implements Serializable {

    @JsonProperty("Id")
    private Long id;

    @JsonProperty("AchievementName")
    private String achievementName;

    @JsonProperty("AchievementType")
    private String achievementType;

    @JsonProperty("Level")
    private String level;

    @JsonProperty("Organization")
    private String organization;

    @JsonProperty("Status")
    private String status;

    @JsonProperty("CreateBy")
    private String createBy;

    @JsonProperty("UpdateBy")
    private String updateBy;

    @JsonProperty("CreateTime")
    private Date createTime;

    @JsonProperty("UpdateTime")
    private Date updateTime;

    @JsonProperty("DeleteTime")
    private Date deleteTime;
}
