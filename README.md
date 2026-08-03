# dp_learn

## Python 版本

本项目要求 Python 3.8（`>=3.8,<3.9`）。

## 使用 uv 创建虚拟环境并安装依赖

前置：已安装 `uv`。

```bash
uv python install 3.8
uv python pin 3.8
uv sync
```

完成后会在项目根目录生成 `.venv/`。

## 依赖解析说明

本项目的依赖版本组合（尤其是 `tensorflow==2.4.0` / `numpy==1.19.5`）主要面向 Linux x86_64。

`uv` 在生成 lock/安装时可能会进行“通用解析”（尝试覆盖多个平台/架构），从而在非目标架构（例如 arm64）上出现分支不可满足的情况。为避免该问题，已在 [pyproject.toml](file:///home/roott/dp_learn/pyproject.toml) 中通过 `tool.uv.environments` 限定解析环境为 Linux x86_64。

### 运行命令

无需手动激活虚拟环境，推荐直接使用：

```bash
uv run python -V
uv run python -c "import tensorflow as tf; print(tf.__version__)"
```

如需激活：

```bash
source .venv/bin/activate
python -V
```
