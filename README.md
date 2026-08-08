# customer-handv2

`customer-handv2` 当前提供一个最小、可测试的 FastAPI 应用基础结构。

## 环境要求

- Python 3.11
- conda 环境：`customer`

## 安装依赖

```powershell
conda activate customer
python -m pip install -r requirements.txt
```

## 启动应用

```powershell
python -m uvicorn app.main:app --reload
```

应用启动后，可访问 `GET http://127.0.0.1:8000/health`。成功响应为：

```json
{
  "status": "ok",
  "service": "customer-handv2"
}
```

健康检查不依赖任何外部服务。

## 运行测试

```powershell
pytest
```

## 项目结构

```text
app/
  __init__.py
  main.py
tests/
  test_health.py
.env.example
.gitignore
AGENTS.md
README.md
requirements.txt
```
