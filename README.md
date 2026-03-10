# Bullshit Paper Generator

一个 Web 应用，使用 AI 生成"无意义但看起来很专业"的学术论文。用户输入一个主题，系统会创建一份完整的 PDF 论文，包含标准的学术部分（摘要、引言、方法论等）、虚假引用和 proper formatting。

## 功能特点

- 输入任意主题，自动生成完整学术论文
- 标准 academic sections: abstract, introduction, methodology, results, conclusion, references
- 生成 fake citations 和参考文献格式（支持 IEEE/APA/Chicago/MLA）
- IEEE-style PDF 格式化输出
- 支持下载 PDF 文件
- 论文画廊浏览历史生成的论文
- 用户评分系统
- 内容审查与安全过滤
- 主题自定义（8种预设主题）
- Demo 模式（无需 API Key）

## 快速开始

访问 [http://localhost:8000](http://localhost:8000) 开始生成论文！

![Demo Screenshot](static/demo-screenshot.png)

## 安装

```bash
cd bullshit-paper-generator
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

## 配置

1. 复制 `.env.example` 到 `.env`

```bash
cp .env.example .env  # Linux/Mac
# 或
copy .env.example .env  # Windows
```

2. 编辑 `.env` 文件，填写你的 OpenAI API Key：

```env
OPENAI_API_KEY=sk-your-actual-openai-api-key-here
```

### 可选配置项

你也可以在 `.env` 中自定义其他配置：

| 变量名 | 默认值 | 说明 |
|--------|--------|------|
| `PORT` | `8000` | 服务器端口 |
| `DEBUG` | `false` | 是否启用调试模式 |
| `LOG_LEVEL` | `INFO` | 日志级别（DEBUG/INFO/WARNING/ERROR） |
| `PAPER_EXPIRY_DAYS` | `30` | 论文保存天数 |

### 验证配置

运行以下命令验证配置是否正确：

```bash
python -c "from src.config import get_config; print('Config loaded successfully')"
```

如果没有设置 API Key，程序会提示缺少必要的配置。

## 运行

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

访问 `http://localhost:8000` 查看应用。

## Docker 部署

### 快速启动

```bash
docker-compose up -d
```

确保当前目录包含 `.env` 文件和 `Dockerfile`。

### 从现有镜像运行

```bash
# 拉取镜像（如果可用）
docker pull <your-image-name>

# 运行容器
docker run -d \
  -p 8000:8000 \
  -e OPENAI_API_KEY=your-key-here \
  -e PORT=8000 \
  bullshit-paper-generator
```

### 构建镜像

```bash
# 使用 docker-compose 构建
docker-compose build

# 手动构建
docker build -t bullshit-paper-generator .
```

### 停止服务

```bash
docker-compose down
```

### 查看日志

```bash
docker-compose logs -f
```

## 技术栈

- **Backend**: FastAPI, Python
- **PDF Generation**: ReportLab
- **AI**: OpenAI API
- **Frontend**: HTML/CSS/JavaScript with Bootstrap
- **Containerization**: Docker, docker-compose

## 开发者指南

### 本地开发设置

1. 克隆项目

```bash
git clone https://github.com/yourusername/bullshit-paper-generator.git
cd bullshit-paper-generator
```

2. 创建虚拟环境并安装依赖

```bash
python -m venv venv
source venv/bin/activate  # Linux/Mac
# 或
venv\Scripts\activate     # Windows

pip install -r requirements.txt
```

3. 配置环境变量

```bash
cp .env.example .env
# 编辑 .env 填写你的 OpenAI API Key
```

4. 运行开发服务器

```bash
uvicorn src.main:app --reload --host 0.0.0.0 --port 8000
```

### 代码结构

```
bullshit-paper-generator/
├── src/               # 源代码目录
│   ├── main.py       # FastAPI 应用入口
│   ├── api_client.py # OpenAI API 客户端
│   ├── templates.py  # 论文模板和随机化逻辑
│   ├── pdf_renderer.py # PDF 渲染器
│   ├── evaluator.py  # 评分系统
│   └── config.py     # 配置管理
├── templates/         # HTML 模板目录
├── data/             # 数据存储目录（papers.json）
├── docker-compose.yml
└── requirements.txt
```

### 运行测试

```bash
# 测试 API 客户端
python src/test_api_client.py

# 测试模板生成
python src/test_templates.py
```

---

## 支持作者

如果您觉得这个项目对您有帮助，欢迎打赏支持！

![Buy Me a Coffee](buymeacoffee.png)

**Buy me a coffee (crypto)**

| 币种 | 地址 |
|------|------|
| BTC | `bc1qc0f5tv577yt59tw8sqaq3tey98xehy32frzd` |
| ETH / USDT | `0x3b7b6c47491e4778157f0756102f134d05070704` |
| SOL | `6Xuk373zc6x6XWcAAuqvbWW92zabJdCmN3CSwpsVM6sd` |
