#!/bin/bash
# 电商竞对监控主脚本

set -e

echo "🛍️ 开始执行电商竞对监控..."

# 设置工作目录
cd "$(dirname "$0")/.."
SCRIPT_DIR="$(pwd)"

echo "工作目录: $SCRIPT_DIR"

# 检查依赖
if ! command -v python3 &> /dev/null; then
    echo "❌ Python3 未安装"
    exit 1
fi

# 创建必要的目录
mkdir -p data reports logs

# 记录开始时间
START_TIME=$(date +%Y-%m-%d\ %H:%M:%S)
echo "监控开始时间: $START_TIME"

# 执行数据采集
echo "📊 开始采集竞品数据..."
python3 scripts/fetch-taobao.py
python3 scripts/fetch-jd.py

# 数据分析
echo "📈 分析数据趋势..."
python3 scripts/analyze-data.py

# 生成日报
echo "📄 生成监控日报..."
python3 scripts/generate-report.py

# 推送到飞书
echo "📤 推送日报到飞书..."
python3 scripts/send-to-feishu.py

# 记录结束时间
END_TIME=$(date +%Y-%m-%d\ %H:%M:%S)
echo "监控结束时间: $END_TIME"

echo "✅ 电商竞对监控任务完成!"

# 记录到日志文件
LOG_FILE="logs/monitor-$(date +%Y%m%d).log"
echo "[$START_TIME -> $END_TIME] 监控任务执行完成" >> "$LOG_FILE"