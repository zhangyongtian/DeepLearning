# Conda 常用命令速查（环境：dl）

## 基础

查看 Conda 版本与信息：

```powershell
conda --version
conda info
```

列出所有环境：

```powershell
conda env list
conda info --envs
```

## 环境管理

创建环境（示例：Python 3.8）：

```powershell
conda create -n dl python=3.8
```

激活 / 退出环境：

```powershell
conda activate dl
conda deactivate
```

删除环境：

```powershell
conda remove -n dl --all
```

## 包管理

安装包：

```powershell
conda install numpy pandas matplotlib
```

指定版本安装：

```powershell
conda install numpy=1.23.2 pandas=1.3.4
```

更新包：

```powershell
conda update numpy
conda update --all
```

卸载包：

```powershell
conda remove numpy
```

搜索包：

```powershell
conda search pytorch
```

查看已安装包：

```powershell
conda list
conda list | findstr torch
```

清理缓存（释放磁盘空间）：

```powershell
conda clean -a
```

## 导出 / 复现环境

导出环境（推荐方式：包含完整依赖，适合复现）：

```powershell
conda env export -n dl > environment.yml
```

从 yml 创建环境： 

```powershell
conda env create -f environment.yml
```

仅导出手动安装的“顶层依赖”（更精简）：

```powershell
conda env export -n dl --from-history > environment.history.yml
```

## 配置加速（国内镜像）

查看当前 channel：

```powershell
conda config --show channels
```

设置清华镜像（常用，适合国内加速）：

```powershell
conda config --set show_channel_urls yes
conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/main/
conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/r/
conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/pkgs/msys2/
```

可选：添加 conda-forge 镜像（包更全，但解析依赖可能更慢）：

```powershell
conda config --add channels https://mirrors.tuna.tsinghua.edu.cn/anaconda/cloud/conda-forge/
```

恢复默认 channel（清空自定义 channel）：

```powershell
conda config --remove-key channels
```

## 常用排错

查看当前 Python 路径与版本（确认是否在 dl 环境）：

```powershell
where python
python --version
```

查看某个包的安装来源与版本：

```powershell
conda list pytorch
```

