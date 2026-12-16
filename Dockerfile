
# 1. 使用 Python 3.12 作为基础镜像
FROM python:3.12-slim

# 2. 设置容器内的工作目录
WORKDIR /app

# 3. 复制依赖文件
COPY requirements.txt .

# 4. 安装 Python 依赖
RUN pip install --no-cache-dir -r requirements.txt

# 5. 复制项目全部代码
COPY . .

# 6. 默认执行 Pytest
CMD ["pytest", "-v"]
