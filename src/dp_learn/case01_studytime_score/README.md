## Case01：学习时长与成绩得分

### 目标（需求）

给定样本数据（学习时长 x 与考试成绩 y），训练一个可解释的回归模型，学习两者的关系；训练完成后保存参数，并使用保存的参数对新的学习时长做成绩预测。

### 数据约定

输入为一列学习时长 x 与一列成绩 y（回归任务）。

若使用 CSV，默认识别以下列名：

- x 列候选：`study_hours` / `study_time` / `hours` / `x`
- y 列候选：`score` / `grade` / `y`

### 模型定义

一元线性回归：

- 预测：ŷ = w·x + b
- 参数：w（斜率）、b（截距）

### 损失函数

均方误差（MSE）：

- L(w, b) = (1/n) · Σ(ŷᵢ − yᵢ)²
- 其中 ŷᵢ = w·xᵢ + b

### 梯度推导（对参数求导）

记 eᵢ = (ŷᵢ − yᵢ)：

- ∂L/∂w = (2/n) · Σ eᵢ · xᵢ
- ∂L/∂b = (2/n) · Σ eᵢ

### 参数更新（梯度下降）

学习率 lr：

- w ← w − lr · ∂L/∂w
- b ← b − lr · ∂L/∂b

### 训练轮次（epochs）

训练循环执行 `epochs` 次梯度更新。

### 训练完成后的推理（预测）

训练保存的参数 `w、b` 用于对任意输入 x 预测：

- y_pred = w·x + b

### 运行方式（推荐 uv）

使用玩具数据训练并保存参数：

```bash
uv run python -m dp_learn.case01_studytime_score.train --epochs 2000 --lr 0.01
```

用保存的参数做预测（默认预测 1/5/10 小时）：

```bash
uv run python -m dp_learn.case01_studytime_score.predict
```

使用你自己的 CSV 数据训练（示例）：

```bash
uv run python -m dp_learn.case01_studytime_score.train --data /abs/path/to/data.csv --epochs 3000 --lr 0.005
```
