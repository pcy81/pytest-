# Pytest + Requests + JSON + Allure API Test Framework

这是一个轻量但完整的接口自动化测试框架示例，包含请求封装、JSON 测试数据参数化、响应断言、数据库断言、Allure 报告结果和 CI 配置。

## 技术栈

- Python 3.10+
- Pytest
- Requests
- JSON
- Allure Pytest
- SQLite
- GitHub Actions

## 项目结构

```text
.
├── common/
│   ├── assertions.py       # 通用断言
│   ├── config_loader.py    # 配置读取
│   ├── data_loader.py      # JSON 数据读取
│   ├── db_client.py        # SQLite 数据库查询
│   └── request_client.py   # Requests 请求封装
├── config/
│   └── config.yaml         # base_url、timeout、database 配置
├── data/
│   └── api_cases.json      # 参数化接口测试数据
├── tests/
│   ├── conftest.py         # Pytest fixture
│   └── test_api_cases.py   # 数据驱动测试用例
├── .github/workflows/
│   └── api-tests.yml       # GitHub Actions 配置
├── pytest.ini
├── requirements.txt
└── README.md
```

## 当前测试接口

测试数据位于 `data/api_cases.json`，当前包含：

- `https://jsonplaceholder.typicode.com/users/1`
- `https://jsonplaceholder.typicode.com/posts/1`
- `https://api.github.com/users/octocat`

其中 GitHub 用户接口是真实公开接口，用于展示框架对真实第三方接口的测试能力。

## 安装依赖

```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate

pip install -r requirements.txt
```

如果本机全局 Python 已安装过其他版本的 pytest，建议直接使用项目虚拟环境运行：

```bash
# Windows
.venv\Scripts\python -m pytest

# macOS / Linux
.venv/bin/python -m pytest
```

## 运行测试

```bash
pytest
```

测试执行后，Allure 原始结果会生成到：

```text
reports/allure-results
```

## 生成 Allure HTML 报告

需要本机已安装 Allure 命令行工具。

Windows 可通过 Scoop 安装：

```bash
scoop install allure
```

macOS 可通过 Homebrew 安装：

```bash
brew install allure
```

生成并打开报告：

```bash
allure generate reports/allure-results -o reports/allure-report --clean
allure open reports/allure-report
```

也可以直接启动临时报告服务：

```bash
allure serve reports/allure-results
```

## 测试数据格式

每条 JSON 用例支持：

- `case_name`：用例名称
- `method`：请求方法，例如 `GET`、`POST`
- `path`：接口路径，支持相对路径和完整 URL
- `params`：查询参数，可选
- `json`：JSON 请求体，可选
- `headers`：请求头，可选
- `expected_status_code`：期望状态码
- `expected_fields`：响应字段断言，使用 JSONPath
- `db_assertions`：数据库断言

示例：

```json
{
  "case_name": "github_get_public_user_octocat",
  "method": "GET",
  "path": "https://api.github.com/users/octocat",
  "headers": {
    "Accept": "application/vnd.github+json"
  },
  "expected_status_code": 200,
  "expected_fields": [
    {
      "jsonpath": "$.login",
      "expected": "octocat"
    }
  ],
  "db_assertions": []
}
```

## 数据库断言

框架内置 SQLite 示例数据库，首次运行时会自动创建 `data/test.db` 并插入演示用户数据。

断言流程：

1. 从 JSON 用例读取 `db_assertions`
2. 执行 SQL
3. 取第一行第一列结果
4. 与 `expected` 比较

如需接入 MySQL 或 PostgreSQL，可在 `common/db_client.py` 中替换数据库连接实现。

## CI

已提供 `.github/workflows/api-tests.yml`。代码 push 或提交 PR 时会自动安装依赖、执行 `pytest`，并上传 `reports/allure-results` 作为构建产物。

Jenkins 也可以通过 `pip install -r requirements.txt`、`pytest`、Allure 插件发布报告的方式接入。
