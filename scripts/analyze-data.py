#!/usr/bin/env python3
# 数据分析脚本

import json
import os
from datetime import datetime, timedelta

def load_monitoring_data():
    """加载监控数据"""
    data_file = os.path.join(os.path.dirname(__file__), "../data/monitoring.json")
    
    if not os.path.exists(data_file):
        print("⚠️ 监控数据文件不存在")
        return {"monitoring_data": []}
    
    with open(data_file, 'r', encoding='utf-8') as f:
        return json.load(f)

def analyze_price_trends(data):
    """分析价格趋势"""
    print("📈 分析价格趋势...")
    
    # 按产品和平台分组
    product_data = {}
    for record in data["monitoring_data"]:
        key = f"{record['product_name']}_{record['platform']}"
        if key not in product_data:
            product_data[key] = []
        product_data[key].append(record)
    
    trends = {}
    
    for product_key, records in product_data.items():
        if len(records) < 2:
            trends[product_key] = {"trend": "数据不足", "change": 0}
            continue
        
        # 按时间排序
        sorted_records = sorted(records, key=lambda x: x["monitor_time"])
        
        # 获取最新和最旧的价格
        latest_price = sorted_records[-1]["current_price"]
        oldest_price = sorted_records[0]["current_price"]
        
        price_change = latest_price - oldest_price
        change_percent = (price_change / oldest_price) * 100 if oldest_price != 0 else 0
        
        if change_percent > 5:
            trend = "上涨"
        elif change_percent < -5:
            trend = "下跌"
        else:
            trend = "稳定"
        
        trends[product_key] = {
            "trend": trend,
            "change": round(change_percent, 2),
            "latest_price": latest_price,
            "oldest_price": oldest_price
        }
    
    return trends

def analyze_sales_ranking(data):
    """分析销量排名"""
    print("📊 分析销量排名...")
    
    # 获取最新数据
    latest_records = []
    products_seen = set()
    
    # 按时间倒序，取每个产品的最新记录
    sorted_data = sorted(data["monitoring_data"], key=lambda x: x["monitor_time"], reverse=True)
    
    for record in sorted_data:
        product_key = f"{record['product_name']}_{record['platform']}"
        if product_key not in products_seen:
            latest_records.append(record)
            products_seen.add(product_key)
    
    # 按销量排序（需要转换销量字符串为数值）
    def sales_to_number(sales_str):
        if "万" in sales_str:
            return float(sales_str.replace("万+", "")) * 10000
        elif "千" in sales_str:
            return float(sales_str.replace("千+", "")) * 1000
        else:
            return float(sales_str.replace("+", ""))
    
    ranked_products = sorted(latest_records, 
                            key=lambda x: sales_to_number(x.get("sales_count", "0")), 
                            reverse=True)
    
    return ranked_products[:10]  # 返回前10名

def generate_analysis_summary(trends, rankings):
    """生成分析摘要"""
    summary = {
        "analysis_time": datetime.now().isoformat(),
        "total_products": len(set([f"{r['product_name']}_{r['platform']}" for r in rankings])),
        "price_trends": trends,
        "sales_rankings": [
            {
                "rank": i+1,
                "product_name": product["product_name"],
                "platform": product["platform"],
                "sales": product.get("sales_count", "未知"),
                "price": product["current_price"]
            }
            for i, product in enumerate(rankings)
        ]
    }
    
    return summary

def save_analysis_result(summary):
    """保存分析结果"""
    analysis_file = os.path.join(os.path.dirname(__file__), "../data/analysis.json")
    
    with open(analysis_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, ensure_ascii=False, indent=2)
    
    print("✅ 分析结果已保存")

def main():
    """主函数"""
    print("🔍 开始数据分析...")
    
    # 加载数据
    data = load_monitoring_data()
    
    if not data["monitoring_data"]:
        print("⚠️ 没有可分析的数据")
        return
    
    # 分析价格趋势
    trends = analyze_price_trends(data)
    
    # 分析销量排名
    rankings = analyze_sales_ranking(data)
    
    # 生成分析摘要
    summary = generate_analysis_summary(trends, rankings)
    
    # 保存分析结果
    save_analysis_result(summary)
    
    # 打印简要结果
    print("\n📋 分析结果摘要:")
    print(f"监控产品数量: {summary['total_products']}")
    print("\n📈 价格趋势:")
    for product_key, trend_info in trends.items():
        print(f"  {product_key}: {trend_info['trend']} ({trend_info['change']}%)")
    
    print("\n🏆 销量排名:")
    for ranking in summary["sales_rankings"][:5]:  # 显示前5名
        print(f"  {ranking['rank']}. {ranking['product_name']} ({ranking['platform']}) - 销量: {ranking['sales']}")
    
    print("\n✅ 数据分析完成")

if __name__ == "__main__":
    main()