-- ----------------------------
-- 1、科研论文表
-- ----------------------------
DROP TABLE IF EXISTS research_paper;
CREATE TABLE research_paper (
  Id              BIGINT(20)      NOT NULL AUTO_INCREMENT    COMMENT '论文ID',
  Title           VARCHAR(200)    DEFAULT ''                 COMMENT '论文标题',
  Author          VARCHAR(200)    DEFAULT ''                 COMMENT '作者',
  Journal         VARCHAR(200)    DEFAULT ''                 COMMENT '发表期刊',
  Type            VARCHAR(100)    DEFAULT ''                 COMMENT '论文类型',
  Level           VARCHAR(100)    DEFAULT ''                 COMMENT '论文等级',
  CreateBy        VARCHAR(64)     DEFAULT ''                 COMMENT '创建者',
  UpdateBy        VARCHAR(64)     DEFAULT ''                 COMMENT '更新者',
  CreateTime      DATETIME                                   COMMENT '创建时间',
  UpdateTime      DATETIME                                   COMMENT '更新时间',
  DeleteTime      DATETIME        DEFAULT NULL               COMMENT '删除时间',
  PRIMARY KEY (Id)
) ENGINE=INNODB AUTO_INCREMENT=1 COMMENT = '科研论文表';

-- ----------------------------
-- 2、科研项目表
-- ----------------------------
DROP TABLE IF EXISTS research_project;
CREATE TABLE research_project (
  Id              BIGINT(20)      NOT NULL AUTO_INCREMENT    COMMENT '项目ID',
  PrjName         VARCHAR(200)    DEFAULT ''                 COMMENT '项目名称',
  PrjCode         VARCHAR(100)    DEFAULT ''                 COMMENT '项目编号',
  PrjStatus       VARCHAR(10)     DEFAULT '0'                COMMENT '项目状态（0正常 1停用）',
  Manager         VARCHAR(100)    DEFAULT ''                 COMMENT '负责人',
  CreateBy        VARCHAR(64)     DEFAULT ''                 COMMENT '创建者',
  UpdateBy        VARCHAR(64)     DEFAULT ''                 COMMENT '更新者',
  CreateTime      DATETIME                                   COMMENT '创建时间',
  UpdateTime      DATETIME                                   COMMENT '更新时间',
  DeleteTime      DATETIME        DEFAULT NULL               COMMENT '删除时间',
  PRIMARY KEY (Id)
) ENGINE=INNODB AUTO_INCREMENT=1 COMMENT = '科研项目表';

-- ----------------------------
-- 3、科研业绩表
-- ----------------------------
DROP TABLE IF EXISTS research_achievement;
CREATE TABLE research_achievement (
  Id              BIGINT(20)      NOT NULL AUTO_INCREMENT    COMMENT '业绩ID',
  AchievementName VARCHAR(200)    DEFAULT ''                 COMMENT '业绩名称',
  AchievementType VARCHAR(100)    DEFAULT ''                 COMMENT '业绩类型',
  Level           VARCHAR(100)    DEFAULT ''                 COMMENT '业绩等级',
  Organization    VARCHAR(200)    DEFAULT ''                 COMMENT '颁发机构',
  Status          VARCHAR(10)     DEFAULT '0'                COMMENT '状态（0正常 1停用）',
  CreateBy        VARCHAR(64)     DEFAULT ''                 COMMENT '创建者',
  UpdateBy        VARCHAR(64)     DEFAULT ''                 COMMENT '更新者',
  CreateTime      DATETIME                                   COMMENT '创建时间',
  UpdateTime      DATETIME                                   COMMENT '更新时间',
  DeleteTime      DATETIME        DEFAULT NULL               COMMENT '删除时间',
  PRIMARY KEY (Id)
) ENGINE=INNODB AUTO_INCREMENT=1 COMMENT = '科研业绩表';
