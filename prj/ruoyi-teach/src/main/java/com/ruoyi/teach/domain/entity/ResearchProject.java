package com.ruoyi.teach.domain.entity;

import com.fasterxml.jackson.annotation.JsonProperty;
import lombok.Data;

import java.io.Serializable;
import java.util.Date;

@Data
public class ResearchProject implements Serializable {

    @JsonProperty("Id")
    private Long id;

    @JsonProperty("PrjName")
    private String prjName;

    @JsonProperty("PrjCode")
    private String prjCode;

    @JsonProperty("PrjStatus")
    private String prjStatus;

    @JsonProperty("Manager")
    private String manager;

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
