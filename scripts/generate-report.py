#!/usr/bin/env python3
# 生成监控日报脚本

import json
import os
from datetime import datetime

def load_analysis_data():
    """加载分析数据"""
    analysis_file = os.path.join(os.path.dirname(__file__), "../data/analysis.json")
    
    if not os.path.exists(analysis_file):
        print("⚠️ 分析数据文件不存在")
        return None
    
    with open(analysis_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def generate_markdown_report(analysis_data):
    """生成Markdown格式的日报"""
    if not analysis_data:
        return "# 监控日报\n\n暂无数据"
    
    report = f"""# 电商竞对监控日报 📊

**监控日期:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}
**监控产品:** {analysis_data.get('total_products', 0)} 个竞品

## 📈 价格变化趋势

| 产品 | 平台 | 当前价格 | 价格趋势 | 变化幅度 |
|------|------|----------|----------|----------|
"""
    
    # 添加价格趋势表格
    trends = analysis_data.get('price_trends', {})
    for product_key, trend_info in trends.items():
        product_name, platform = product_key.split('_')
        current_price = trend_info.get('latest_price', 0)
        trend = trend_info.get('trend', '未知')
        change = trend_info.get('change', 0)
        
        report += f"| {product_name} | {platform} | ¥{current_price} | {trend} | {change}% |\n"
    
    report += "\n## 📊 销量数据\n\n"
    
    # 添加销量排名
    rankings = analysis_data.get('sales_rankings', [])
    if rankings:
        report += "| 排名 | 产品 | 平台 | 销量 | 价格 |\n"
        report += "|------|------|------|------|------|\n"
        
        for ranking in rankings[:10]:  # 显示前10名
            report += f"| {ranking['rank']} | {ranking['product_name']} | {ranking['platform']} | {ranking['sales']} | ¥{ranking['price']} |\n"
    
    report += "\n## 💡 竞品洞察\n\n"
    
    # 生成洞察
    insights = []
    if len(trends) > 0:
        up_count = sum(1 for t in trends.values() if t.get('trend') == '上涨')
        down_count = sum(1 for t in trends.values() if t.get('trend') == '下跌')
        
        if up_count > down_count:
            insights.append("📈 整体市场价格呈现上涨趋势")
        elif down_count > up_count:
            insights.append("📉 整体市场价格呈现下跌趋势")
        else:
            insights.append("📊 市场价格相对稳定")
    
    if rankings:
        top_product = rankings[0]
        insights.append(f"🏆 **{top_product['product_name']}** 在当前监控产品中销量领先")
    
    if not insights:
        insights.append("🔍 需要更多数据来生成详细洞察")
    
    for insight in insights:
        report += f"- {insight}\n"
    
    report += "\n## 🎯 行动建议\n\n"
    
    # 生成建议
    suggestions = [
        "🔍 持续监控竞品价格变化，及时调整定价策略",
        "📊 关注销量领先产品的营销策略",
        "⏰ 建议每天固定时间进行监控，建立数据趋势"
    ]
    
    for suggestion in suggestions:
        report += f"- {suggestion}\n"
    
    report += f"\n---\n*数据来源: 淘宝、京东 | 生成时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}*"
    
    return report

def save_report(report_content):
    """保存日报文件"""
    reports_dir = os.path.join(os.path.dirname(__file__), "../reports")
    os.makedirs(reports_dir, exist_ok=True)
    
    report_file = os.path.join(reports_dir, f"daily-report-{datetime.now().strftime('%Y%m%d-%H%M')}.md")
    
    with open(report_file, 'w', encoding='utf-8') as f:
        f.write(report_content)
    
    print(f"✅ 日报已保存: {report_file}")
    return report_file

def main():
    """主函数"""
    print("📄 开始生成监控日报...")
    
    # 加载分析数据
    analysis_data = load_analysis_data()
    
    if not analysis_data:
        print("⚠️ 没有分析数据，生成空报告")
        report_content = "# 电商竞对监控日报\n\n暂无监控数据，请先运行数据采集和分析脚本。"
    else:
        # 生成日报内容
        report_content = generate_markdown_report(analysis_data)
    
    # 保存日报
    report_file = save_report(report_content)
    
    # 打印日报摘要
    print("\n📋 日报摘要:")
    lines = report_content.split('\n')
    for line in lines[:15]:  # 显示前15行
        if line.strip():
            print(f"  {line}")
    
    print(f"\n✅ 监控日报生成完成: {report_file}")
    
    return report_file

if __name__ == "__main__":
    main()