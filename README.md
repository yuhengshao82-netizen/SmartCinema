# 🎬 SmartCinema — 智能影院管理平台

<p align="center">
  <img src="https://img.shields.io/badge/Django-6.0-092E20?logo=django&logoColor=white" alt="Django" />
  <img src="https://img.shields.io/badge/Vue.js-2.7-4FC08D?logo=vue.js&logoColor=white" alt="Vue.js" />
  <img src="https://img.shields.io/badge/Bootstrap-5.3-7952B3?logo=bootstrap&logoColor=white" alt="Bootstrap" />
  <img src="https://img.shields.io/badge/Python-3.13-3776AB?logo=python&logoColor=white" alt="Python" />
  <img src="https://img.shields.io/badge/License-MIT-green" alt="License" />
</p>

<p align="center">
  <strong>基于 Django REST Framework + Vue.js 构建的企业级影院资产管理系统</strong>
</p>

---

## 📖 项目简介

SmartCinema 是一款功能完善的智能影院管理平台，采用前后端分离架构，提供从电影资产管理、用户互动社区到数据可视化分析的全链路解决方案。系统支持电影信息的增删改查、分类筛选、评分点赞、树状评论、Excel 数据导出等核心功能，配备精美的现代化 UI 界面。

## ✨ 核心特性

### 🎯 资产管理
- **电影 CRUD** — 完整的电影信息录入、编辑、删除功能
- **多维关联** — 支持导演、演员、标签、分类等多维度关联管理
- **封面上传** — 支持电影封面图片上传与展示
- **数据导出** — 一键导出 Excel 报表，支持过滤后数据导出

### 🔍 检索与筛选
- **全文搜索** — 支持按电影标题、导演名称、简介进行模糊检索
- **分类筛选** — 按电影分类快速过滤（芯片式交互）
- **评分过滤** — 一键筛选 8 分以上高分影片
- **多维排序** — 支持按最新入库、评分最高、点赞最高排序

### 💬 互动社区
- **树状评论** — 支持多级嵌套回复，@提及功能
- **用户评分** — 1-10 分制评分系统，自动计算平均分
- **点赞系统** — 电影点赞功能，带交互动画
- **权限控制** — 登录用户可评论评分，游客只读

### 📊 数据可视化
- **资产分布图** — Chart.js 驱动的资产类型分布饼图
- **质量分析图** — 分类评分均值柱状图分析
- **核心指标** — 实时展示电影总数、平均评分、总点赞等关键指标

### 🛡️ 安全与性能
- **Token 认证** — 基于 DRF Token 的用户鉴权体系
- **权限分级** — 管理员/运营人员角色权限控制
- **接口限流** — 多层限流策略（匿名用户/登录用户/高频操作）
- **查询优化** — select_related + prefetch_related 解决 N+1 问题
- **数据分页** — 默认每页 8 条，支持翻页浏览

## 🏗️ 技术架构

```
┌─────────────────────────────────────────────────────────┐
│                      Frontend Layer                      │
│  Vue.js 2.7 + Bootstrap 5.3 + Axios + Chart.js          │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│  │ 登录模块 │  │ 数据看板 │  │ 电影列表 │  │ 详情弹窗│ │
│  └──────────┘  └──────────┘  └──────────┘  └─────────┘ │
└─────────────────────────┬───────────────────────────────┘
                          │ HTTP REST API
┌─────────────────────────▼───────────────────────────────┐
│                      Backend Layer                       │
│  Django 6.0 + Django REST Framework + Django Filters    │
│  ┌──────────┐  ┌──────────┐  ┌──────────┐  ┌─────────┐ │
│  │ Movie    │  │ Comment  │  │ Category │  │ Rating  │ │
│  │ ViewSet  │  │ ViewSet  │  │ ViewSet  │  │ System  │ │
│  └──────────┘  └──────────┘  └──────────┘  └─────────┘ │
└─────────────────────────┬───────────────────────────────┘
                          │ ORM
┌─────────────────────────▼───────────────────────────────┐
│                      Data Layer                          │
│  SQLite3 + Media Storage (ImageField)                   │
└─────────────────────────────────────────────────────────┘
```

## 📦 项目结构

```
SmartCinema/
├── backend/                    # Django 后端
│   ├── core/                   # 项目配置
│   │   ├── settings.py         # 全局配置（REST Framework、CORS、限流等）
│   │   ├── urls.py             # 根路由
│   │   └── wsgi.py             # WSGI 入口
│   ├── movies/                 # 核心业务模块
│   │   ├── models.py           # 数据模型（Movie, Comment, Rating 等）
│   │   ├── views.py            # ViewSet（CRUD、点赞、评分、导出）
│   │   ├── serializers.py      # 序列化器
│   │   ├── filters.py          # 自定义过滤器
│   │   ├── permissions.py      # 权限控制
│   │   └── urls.py             # 路由配置
│   ├── media/                  # 媒体文件存储
│   │   └── covers/             # 电影封面
│   ├── migrations/             # 数据库迁移
│   ├── manage.py               # Django 管理脚本
│   └── db.sqlite3              # SQLite 数据库
├── frontend/                   # 前端页面
│   └── index.html              # 单页应用（Vue.js + Bootstrap）
└── .vscode/                    # VS Code 配置
```

## 🚀 快速开始

### 环境要求

- Python 3.13+
- 现代浏览器（Chrome / Edge / Firefox）

### 后端启动

```bash
# 1. 进入后端目录
cd backend

# 2. 创建虚拟环境（推荐）
python -m venv venv
venv\Scripts\activate   # Windows
# source venv/bin/activate  # macOS/Linux

# 3. 安装依赖
pip install django djangorestframework django-cors-headers django-filter openpyxl Pillow

# 4. 数据库迁移
python manage.py migrate

# 5. 创建超级管理员
python manage.py createsuperuser

# 6. 启动开发服务器
python manage.py runserver
```

后端服务将运行在 `http://localhost:8000`

### 前端使用

前端采用 **CDN 在线加载** 方式引入依赖（Bootstrap、Vue.js、Chart.js、Axios），**无需本地安装任何前端包**，直接打开即可使用。

**方式一：直接打开**
双击 `frontend/index.html` 文件，在浏览器中运行。

**方式二：使用静态服务器（推荐）**
```bash
cd frontend
python -m http.server 8080
```

前端页面将运行在 `http://localhost:8080`

### API 端点

| 端点 | 方法 | 描述 | 权限 |
|------|------|------|------|
| `/api/movies/` | GET | 获取电影列表（支持分页、搜索、筛选） | 所有人 |
| `/api/movies/` | POST | 创建电影 | 管理员 |
| `/api/movies/{id}/` | PUT/DELETE | 更新/删除电影 | 管理员 |
| `/api/movies/{id}/like/` | POST | 点赞电影 | 登录用户 |
| `/api/movies/{id}/rate/` | POST | 评分电影（1-10分） | 登录用户 |
| `/api/movies/export_excel/` | GET | 导出 Excel 报表 | 登录用户 |
| `/api/categories/` | GET/POST | 分类管理 | GET: 所有人 / POST: 管理员 |
| `/api/categories/stats/` | GET | 分类统计数据 | 登录用户 |
| `/api/comments/` | GET/POST | 评论管理 | GET: 所有人 / POST: 登录用户 |
| `/api/directors/` | GET/POST | 导演管理 | 同上 |
| `/api/actors/` | GET/POST | 演员管理 | 同上 |
| `/api/api-token-auth/` | POST | 获取 Token | 所有人 |

## 📊 数据模型

```
┌─────────────┐       ┌─────────────┐       ┌─────────────┐
│   Movie     │       │  Category   │       │  Director   │
├─────────────┤       ├─────────────┤       ├─────────────┤
│ title       │───┐   │ name        │   ┌───│ name        │
│ rating      │   │   └─────────────┘   │   │ bio         │
│ cover       │   └──< FK               │   │ country     │
│ summary     │                         └──< FK
│ likes       │                                   
│ created_at  │       ┌─────────────┐       ┌─────────────┐
└─────────────┘       │    Tag      │       │   Actor     │
    │                 ├─────────────┤       ├─────────────┤
    │                 │ name        │       │ name        │
    │                 └─────────────┘       │ photo       │
    │                  M2M (多对多)          └─────────────┘
    │                 M2M (多对多)            M2M (多对多)
    ▼
┌─────────────┐       ┌─────────────┐
│  Comment    │       │   Rating    │
├─────────────┤       ├─────────────┤
│ content     │       │ score       │
│ parent (自关联)      │ movie (FK)  │
│ movie (FK)  │       │ user (FK)   │
│ user (FK)   │       └─────────────┘
└─────────────┘
```

## 🎨 界面预览

系统提供以下核心界面模块：

- **登录页面** — 简洁的鉴权登录入口
- **数据看板** — 核心指标卡片 + Chart.js 可视化图表
- **电影列表** — 卡片式布局，支持筛选芯片、搜索栏、排序选择器
- **电影详情** — 全屏弹窗，含海报展示、评分交互、树状评论区
- **管理功能** — 新增/编辑/删除电影模态框（仅管理员可见）

## 🔧 配置说明

### REST Framework 配置

```python
REST_FRAMEWORK = {
    'DEFAULT_PAGINATION_CLASS': 'rest_framework.pagination.PageNumberPagination',
    'PAGE_SIZE': 8,
    'DEFAULT_AUTHENTICATION_CLASSES': [
        'rest_framework.authentication.TokenAuthentication',
        'rest_framework.authentication.SessionAuthentication',
    ],
    'DEFAULT_PERMISSION_CLASSES': [
        'rest_framework.permissions.IsAuthenticatedOrReadOnly',
    ],
    'DEFAULT_THROTTLE_RATES': {
        'anon': '100/day',
        'user': '1000/hour',
        'burst': '2/second',
        'movie_default': '60/min'
    },
}
```

### CORS 配置

开发环境已开启跨域支持（`CORS_ALLOW_ALL_ORIGINS = True`），生产环境请根据实际需求配置允许的域名。

## 📝 开发计划

- [ ] 用户注册与个人资料管理
- [ ] 电影收藏与观影清单功能
- [ ] 评论举报与内容审核机制
- [ ] 推荐算法（基于协同过滤）
- [ ] 移动端响应式适配优化
- [ ] PostgreSQL / MySQL 数据库支持
- [ ] Docker 容器化部署
- [ ] CI/CD 自动化流水线

## 📄 许可证

本项目采用 MIT 许可证。

## 🤝 贡献

欢迎提交 Issue 和 Pull Request！

---

<p align="center">
  Made with ❤️ by SmartCinema Team
</p>
