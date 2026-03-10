# Contributing to Bullshit Paper Generator

欢迎为 Bullshit Paper Generator 做贡献！这是一个旨在生成"无意义但看起来很专业"学术论文的 Web 应用。

## 开始之前

- 使用 GitHub 的 issue 和 PR 流程进行所有沟通
- 如果您有新想法，先创建 issue 讨论

## 开发流程

1. Fork 本仓库
2. 创建您的特性分支 (`git checkout -b feature/AmazingFeature`)
3. 提交您的更改 (`git commit -m 'Add some AmazingFeature'`)
4. 推送到分支 (`git push origin feature/AmazingFeature`)
5. 开启一个 Pull Request

## 代码风格

### Python

- 遵循 [PEP 8](https://peps.python.org/pep-0008/) 规范
- 使用类型提示（type hints）
- 添加 docstrings 描述函数用途

```python
def generate_abstract(topic: str) -> str:
    """Generate a 150-word academic abstract for the given topic.

    Args:
        topic: The subject area for the paper

    Returns:
        A generated abstract string
    """
    # implementation
```

### JavaScript

- 使用 ES6+ 特性
- 遵循 Airbnb JavaScript Style Guide

## 项目结构约定

```
bullshit-paper-generator/
├── src/               # 源代码目录（见上方技术栈说明）
├── templates/         # HTML 模板目录
├── data/             # 数据存储目录
└── tests/            # 测试文件目录（推荐）
```

## 添加新功能

1. 在 `src/` 目录下创建模块
2. 遵循单一职责原则
3. 编写测试验证功能
4. 更新文档

## 报告问题

使用 GitHub issue template 描述您的问题：

- 期望的行为
- 实际行为
- 复现步骤
- 环境信息（OS, Python version, etc.）

## 提问

欢迎在 issues 中提出任何问题！

## 认证

本项目采用 [CLA](https://en.wikipedia.org/wiki/Contributor_License_Agreement)。

---