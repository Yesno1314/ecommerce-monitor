# Ecommerce Monitor - 电商竞对监控技能

![Python](https://img.shields.io/badge/python-3.8+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)

一个专业的电商竞对监控工具，支持淘宝、京东等平台的竞品价格、销量、评价数据自动采集和智能分析。

## ✨ 功能特性

- ✅ **多平台监控** - 支持淘宝、京东等主流电商平台
- ✅ **实时数据采集** - 自动获取价格、销量、评价等关键数据
- ✅ **智能分析** - 价格趋势分析、销量排名、竞品对比
- ✅ **日报生成** - 自动生成竞品监控日报
- ✅ **飞书集成** - 支持推送到飞书群或个人
- ✅ **定时任务** - 支持cron定时执行监控

## 🚀 快速开始

### 环境要求

- Python 3.8+
- requests
- beautifulsoup4

### 安装依赖

```bash
pip install requests beautifulsoup4
```

### 配置监控

1. 编辑 `config/monitoring-config.yaml` 配置监控目标
2. 设置飞书webhook地址
3. 运行监控脚本

```bash
# 单次运行
python scripts/monitor.sh

# 定时运行（每天9点）
0 9 * * * /path/to/scripts/monitor.sh
```

## 📁 项目结构

```
ecommerce-monitor/
├── SKILL.md              # 技能文档
├── README.md            # 项目说明
├── scripts/             # 脚本目录
│   ├── fetch-taobao.py  # 淘宝数据采集
│   ├── fetch-jd.py      # 京东数据采集
│   ├── analyze-data.py  # 数据分析
│   ├── generate-report.py # 日报生成
│   ├── send-to-feishu.py # 飞书推送
│   └── monitor.sh       # 主监控脚本
├── data/                # 数据存储
│   ├── monitoring.json  # 监控数据
│   └── analysis.json   # 分析结果
├── reports/             # 日报存储
├── config/              # 配置文件
└── logs/                # 日志文件
```

## 📊 数据示例

### 监控数据格式

```json
{
  "product_id": "商品ID",
  "platform": "taobao",
  "product_name": "产品名称",
  "current_price": 129.00,
  "sales_count": "5000+",
  "rating_score": 4.8,
  "monitor_time": "2026-03-27T10:00:00"
}
```

### 日报示例

```markdown
# 电商竞对监控日报 📊

**监控日期:** 2026-03-27
**监控产品:** 2个竞品

## 价格变化趋势
| 产品 | 平台 | 当前价格 | 趋势 | 变化幅度 |
|------|------|----------|------|----------|
| 产品A | 淘宝 | ¥129.00 | 下跌 | -5.2% |
| 产品B | 京东 | ¥199.00 | 上涨 | +3.1% |

## 销量排名
| 排名 | 产品 | 平台 | 销量 | 价格 |
|------|------|------|------|------|
| 1 | 产品B | 京东 | 2万+ | ¥199.00 |
| 2 | 产品A | 淘宝 | 5000+ | ¥129.00 |
```

## 🔧 配置说明

### 监控配置 (config/monitoring-config.yaml)

```yaml
monitoring:
  targets:
    - name: "竞品A"
      platform: "taobao"
      url: "https://item.taobao.com/item.htm?id=xxx"
      enabled: true
    - name: "竞品B"
      platform: "jd"
      url: "https://item.jd.com/xxx.html"
      enabled: true
  
  schedule:
    frequency: "daily"
    time: "09:00"
    
  feishu:
    enabled: true
    webhook_url: "https://open.feishu.cn/open-apis/bot/v2/hook/xxx"
```

## 🛠️ 使用示例

### 手动运行监控

```bash
# 运行淘宝监控
python scripts/fetch-taobao.py

# 运行京东监控
python scripts/fetch-jd.py

# 生成分析报告
python scripts/analyze-data.py

# 生成日报
python scripts/generate-report.py

# 推送飞书
python scripts/send-to-feishu.py
```

### 定时监控

```bash
# 每天9点执行完整监控
0 9 * * * cd /path/to/ecommerce-monitor && python scripts/monitor.sh

# 每小时监控一次（测试用）
0 * * * * cd /path/to/ecommerce-monitor && python scripts/monitor.sh
```

## 🐛 故障排除

### 常见问题

1. **页面无法访问**
   - 检查网络连接
   - 验证URL是否正确
   - 检查反爬虫机制

2. **数据提取失败**
   - 更新页面选择器
   - 检查页面结构变化
   - 添加备用提取方案

3. **飞书推送失败**
   - 验证webhook地址
   - 检查网络权限
   - 查看错误日志

## 🤝 贡献指南

欢迎提交Issue和Pull Request来改进这个项目！

## 📄 许可证

本项目采用 MIT 许可证 - 详见 [LICENSE](LICENSE) 文件

## 📞 联系我们

- 项目主页: [GitHub Repository]
- 问题反馈: [Issues]
- 邮箱: [your-email@example.com]

---

*数据驱动的决策是电商竞争的核心优势*