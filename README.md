# 实验结论复核与发布冻结工作台

## 项目简介

本项目是一个前后端分离的 A/B 实验结论复核与发布冻结工作台，用于产品团队在 A/B 实验结束后，复核样本量、指标口径、异常波动、实验记录和结论建议，决定是否冻结结论并进入版本发布。

## 项目结构

```
B00003/
├── frontend/                  # 前端项目
│   ├── src/
│   │   ├── components/        # Vue 组件
│   │   ├── pages/            # 页面
│   │   ├── features/         # 功能模块
│   │   ├── services/         # API 服务
│   │   ├── stores/           # Pinia 状态管理
│   │   ├── types/            # TypeScript 类型定义
│   │   ├── utils/            # 工具函数
│   │   ├── styles/           # 样式文件
│   │   ├── router/           # 路由配置
│   │   ├── App.vue           # 根组件
│   │   └── main.ts          # 入口文件
│   ├── tests/                # 前端测试
│   ├── package.json
│   └── vite.config.ts
│
├── backend/                   # 后端项目
│   ├── src/
│   │   ├── api/              # API 路由
│   │   ├── config/           # 配置
│   │   ├── db/               # 数据库连接
│   │   ├── models/           # SQLAlchemy 模型
│   │   ├── repositories/    # 数据访问层
│   │   ├── schemas/          # Pydantic schemas
│   │   ├── seed/             # 种子数据
│   │   ├── services/        # 业务逻辑层
│   │   └── main.py          # FastAPI 应用
│   ├── tests/               # 后端测试
│   ├── requirements.txt
│   └── experiment_review.db  # SQLite 数据库
│
├── scripts/                   # 脚本
├── README.md
└── .env.example
```

## 技术栈

### 前端
- Vue 3 + Composition API
- TypeScript
- Vite
- Naive UI
- Pinia (状态管理)
- Vue Router

### 后端
- Python 3.9+
- FastAPI
- SQLAlchemy
- Pydantic
- SQLite

## 后端安装与启动

### 1. 安装依赖

```bash
cd backend
pip install -r requirements.txt
```

### 2. 初始化数据库

数据库会在首次启动时自动创建，无需手动初始化。

### 3. 导入种子数据

```bash
cd backend/src
python -c "from seed import generate_seed_data; generate_seed_data()"
```

或使用脚本：

```bash
cd backend
python -c "from src.seed import generate_seed_data; generate_seed_data()"
```

### 4. 启动后端服务

```bash
cd backend
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

或直接运行：

```bash
cd backend/src
uvicorn main:app --reload --host 0.0.0.0 --port 8000
```

后端服务启动后，访问 http://localhost:8000 查看 API 文档。

## 前端安装与启动

### 1. 安装依赖

```bash
cd frontend
npm install
```

### 2. 启动前端服务

```bash
npm run dev
```

前端服务启动后，访问 http://localhost:3000

## API 接口列表

### 实验管理
- `GET /api/v1/experiments` - 获取实验列表
- `GET /api/v1/experiments/{id}` - 获取实验详情
- `GET /api/v1/experiments/pending-review` - 获取待复核实验
- `POST /api/v1/experiments` - 创建实验
- `PUT /api/v1/experiments/{id}` - 更新实验
- `PATCH /api/v1/experiments/{id}/status` - 更新实验状态
- `DELETE /api/v1/experiments/{id}` - 删除实验

### 版本管理
- `GET /api/v1/versions` - 获取版本列表
- `GET /api/v1/versions/{id}` - 获取版本详情
- `GET /api/v1/versions/experiment/{experiment_id}` - 获取实验的版本
- `POST /api/v1/versions` - 创建版本
- `PUT /api/v1/versions/{id}` - 更新版本
- `DELETE /api/v1/versions/{id}` - 删除版本

### 指标管理
- `GET /api/v1/metrics` - 获取指标列表
- `GET /api/v1/metrics/{id}` - 获取指标详情
- `GET /api/v1/metrics/experiment/{experiment_id}` - 获取实验的指标
- `POST /api/v1/metrics` - 创建指标
- `PUT /api/v1/metrics/{id}` - 更新指标
- `DELETE /api/v1/metrics/{id}` - 删除指标

### 样本统计
- `GET /api/v1/sample-stats` - 获取样本统计列表
- `GET /api/v1/sample-stats/{id}` - 获取样本统计详情
- `GET /api/v1/sample-stats/version/{version_id}` - 获取版本的样本统计
- `POST /api/v1/sample-stats` - 创建样本统计
- `PUT /api/v1/sample-stats/{id}` - 更新样本统计
- `DELETE /api/v1/sample-stats/{id}` - 删除样本统计

### 异常事件
- `GET /api/v1/anomaly-events` - 获取异常事件列表
- `GET /api/v1/anomaly-events/unresolved` - 获取未解决异常
- `GET /api/v1/anomaly-events/{id}` - 获取异常事件详情
- `GET /api/v1/anomaly-events/experiment/{experiment_id}` - 获取实验的异常
- `POST /api/v1/anomaly-events` - 创建异常事件
- `PUT /api/v1/anomaly-events/{id}` - 更新异常事件
- `POST /api/v1/anomaly-events/{id}/resolve` - 标记异常已解决
- `DELETE /api/v1/anomaly-events/{id}` - 删除异常事件

### 复核意见
- `GET /api/v1/review-comments` - 获取复核意见列表
- `GET /api/v1/review-comments/{id}` - 获取复核意见详情
- `GET /api/v1/review-comments/experiment/{experiment_id}` - 获取实验的复核意见
- `POST /api/v1/review-comments` - 创建复核意见
- `PUT /api/v1/review-comments/{id}` - 更新复核意见
- `DELETE /api/v1/review-comments/{id}` - 删除复核意见

### 冻结结论
- `GET /api/v1/freeze-orders` - 获取冻结单列表
- `GET /api/v1/freeze-orders/pending` - 获取待审批冻结单
- `GET /api/v1/freeze-orders/{id}` - 获取冻结单详情
- `GET /api/v1/freeze-orders/experiment/{experiment_id}` - 获取实验的冻结单
- `POST /api/v1/freeze-orders` - 创建冻结单
- `PUT /api/v1/freeze-orders/{id}` - 更新冻结单
- `POST /api/v1/freeze-orders/{id}/approve` - 审批通过
- `POST /api/v1/freeze-orders/{id}/reject` - 审批驳回
- `POST /api/v1/freeze-orders/{id}/note` - 追加备注
- `DELETE /api/v1/freeze-orders/{id}` - 删除冻结单

### 发布关联
- `GET /api/v1/release-relations` - 获取发布关联列表
- `GET /api/v1/release-relations/{id}` - 获取发布关联详情
- `GET /api/v1/release-relations/freeze-order/{freeze_order_id}` - 获取冻结单的发布关联
- `POST /api/v1/release-relations` - 创建发布关联
- `DELETE /api/v1/release-relations/{id}` - 删除发布关联

### 可信度评分
- `GET /api/v1/credibility/{experiment_id}` - 获取实验可信度评分

### 统计汇总
- `GET /api/v1/statistics` - 获取统计汇总

## 核心页面入口

1. **首页仪表盘** (`/`) - 显示待复核实验队列、待审批冻结单、最近活动
2. **实验列表** (`/experiments`) - 展示所有实验，支持状态筛选
3. **实验详情** (`/experiments/:id`) - 展示实验完整信息，包含摘要、可信度评分、指标口径、样本校验、异常记录、评审意见、冻结结论等
4. **统计页** (`/statistics`) - 展示复核统计数据

## 种子数据说明

种子数据包含：
- 12 个实验方案
- 12 个实验版本
- 约 40+ 个指标定义
- 约 24+ 个样本统计记录
- 约 10+ 个异常事件
- 约 20+ 个复核意见
- 若干冻结单和发布关联记录

数据可通过以下命令重置：

```bash
# 删除数据库并重新生成
rm backend/experiment_review.db
cd backend
python -c "from src.seed import generate_seed_data; generate_seed_data()"
```

## 运行测试

### 后端测试

```bash
cd backend
pip install pytest httpx
pytest tests/ -v
```

### 前端测试

```bash
cd frontend
npm install
npm run test
```

## 领域规则

1. **样本量限制**：样本量低于最小阈值的 80% 时，不能冻结结论
2. **指标冲突检测**：核心指标和护栏指标方向冲突时，系统会标记争议
3. **提前停止折扣**：实验提前停止时，可信度评分会有 15% 的折扣
4. **冻结后只读**：结论冻结后，只允许追加备注，不允许修改指标
5. **可信度评分**：根据样本量达成率、异常事件数、指标一致性和观察周期计算

## 开发说明

- 前端 API 请求代理到 `/api` 路径，Vite 配置已将 `/api` 代理到后端 `8000` 端口
- 后端 API 文档地址：http://localhost:8000/docs
- 数据库使用 SQLite，文件位于 `backend/experiment_review.db`

## License

MIT
