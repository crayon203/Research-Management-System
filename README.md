# Helm 后台管理系统

<div align="center">
  <img src="https://s3.bmp.ovh/imgs/2021/12/3c6ddcf3877171c9.png" width="120" />
  <h3>快速开发平台</h3>
  <p>
    基于 Gin + Vue3 前后端分离架构，代码精简，开箱即用
  </p>
  <p>
    <img src="https://img.shields.io/badge/Vue-3.2-4FC08D?logo=vue.js" alt="Vue" />
    <img src="https://img.shields.io/badge/TypeScript-4.4-3178C6?logo=typescript" alt="TypeScript" />
    <img src="https://img.shields.io/badge/Vite-2.5-646CFF?logo=vite" alt="Vite" />
    <img src="https://img.shields.io/badge/Element_Plus-1.1-409EFF?logo=element" alt="Element Plus" />
    <img src="https://img.shields.io/badge/License-MIT-green.svg" alt="License" />
  </p>
</div>

---

## 🌈 平台简介

- 前后端分离架构，后端采用 Go 语言 + Gin 框架，代码简洁，逻辑清晰
- 前端采用 Vue 3 + TypeScript + Vite 2 + Element Plus，适配手机、平板、PC，内置多种 UI 组件
- 高效率开发，使用代码生成器一键生成前后端代码，可在线预览
- 完善的权限认证系统，包含菜单按钮权限、API 权限、部门权限
- 多数据库支持：同时支持 MySQL、PostgreSQL 等数据库，按需切换

---

## 🚀 技术栈

| 类别 | 技术 |
|------|------|
| 前端框架 | Vue 3.2 |
| 开发语言 | TypeScript 4.4 |
| 构建工具 | Vite 2.5 |
| UI 组件库 | Element Plus 1.1 |
| 状态管理 | Vuex 4 |
| 路由 | Vue Router 4 |
| 图表 | ECharts 5 |
| 国际化 | Vue I18n 9 |
| CSS 预处理 | Sass |
| 代码规范 | ESLint + Prettier |

---

## ⚡ 内置功能

1. **用户管理** — 系统操作者配置与管理
2. **部门管理** — 组织机构（公司、部门、小组）树结构，支持数据权限
3. **岗位管理** — 用户所属职务配置
4. **菜单管理** — 系统菜单、操作权限、按钮权限标识配置
5. **角色管理** — 角色菜单、API 权限分配、按机构进行数据范围权限划分
6. **字典管理** — 系统中固定数据的维护
7. **参数管理** — 系统动态配置参数
8. **通知公告** — 系统通知公告信息发布维护
9. **操作日志** — 系统操作日志记录与查询；异常信息日志记录与查询
10. **登录日志** — 系统登录日志记录与查询，包含登录异常
11. **在线用户** — 当前系统中活跃用户状态监控
12. **定时任务** — 在线任务调度（添加、修改、删除），包含执行结果日志
13. **代码生成** — 前后端代码生成（Go、Vue、SQL），支持 CRUD 下载
14. **系统接口** — 根据业务代码自动生成 API 接口文档
15. **服务监控** — 监视系统 CPU、内存、磁盘、堆栈等信息

---

## 📂 前端工程结构

```
VueProjectFront
├── public                 # 静态资源（不参与编译）
├── src
│   ├── api                # API 请求
│   ├── assets             # 本地静态资源
│   ├── components         # 业务通用组件
│   ├── i18n               # 国际化
│   ├── layout             # 布局组件
│   ├── router             # Vue Router
│   ├── store              # Vuex 状态管理
│   ├── theme              # CSS 主题样式
│   ├── utils              # 工具库
│   ├── views              # 业务页面
│   ├── App.vue            # Vue 模板入口
│   └── main.ts            # Vue 入口
├── .env                   # 环境变量
├── .env.development       # 开发环境变量
├── .env.production        # 生产环境变量
├── .eslintrc.js           # ESLint 配置
├── .prettierrc.js         # Prettier 配置
├── index.html             # HTML 入口
├── package.json           # 依赖配置
├── tsconfig.json          # TypeScript 配置
├── vite.config.ts         # Vite 配置
└── README.md
```

---

## 📦 后端工程结构

| 模块 | 说明 |
|------|------|
| `base` | 自封装 Gin 框架和工具类 |
| `docs` | API 接口文档 |
| `initialize` | 系统初始化 |
| `resource` | 文件导出目录 |
| `static` | 前端构建产物 |
| `system` | 系统模块 |

---

## 🔧 快速开始

### 环境要求

- Node.js >= 14
- npm 或 yarn

### 安装与运行

```bash
# 克隆项目
git clone https://github.com/你的用户名/仓库名.git

# 进入前端目录
cd 仓库名/VueProjectFront

# 安装依赖
npm install

# 启动开发服务器
npm run dev
```

浏览器访问 `http://localhost:7789` 即可预览。

### 构建生产版本

```bash
npm run build
```

构建产物默认输出到 `D:\Project\dist`，可在 `vite.config.ts` 中修改 `build.outDir`。

---

## 🍉 开发计划

- 📋 代码生成器
- 📋 资源文件管理中心
- 📋 任务调度系统
- 📋 监控系统
- 📋 移动开发平台（基于 uni-app）
- 📋 工作流
- 📋 大屏系统
- 📋 报表系统

---

## 📄 许可证

本项目基于 [MIT License](LICENSE) 开源。

