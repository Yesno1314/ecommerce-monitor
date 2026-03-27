#!/usr/bin/env python3
# 京东竞品数据采集脚本

import json
import time
import os
from datetime import datetime
import random

def load_config():
    """加载监控配置"""
    # 简化配置加载
    return {
        "targets": [
            {
                "name": "京东示例竞品",
                "platform": "jd", 
                "url": "https://item.jd.com/示例ID.html",
                "enabled": True
            }
        ]
    }

def fetch_jd_price(url):
    """模拟获取京东价格"""
    return round(random.uniform(100, 300), 2)

def fetch_jd_sales(url):
    """模拟获取京东销量"""
    sales_options = ["200+", "1000+", "5000+", "2万+", "10万+", "50万+"]
    return random.choice(sales_options)

def fetch_jd_rating(url):
    """模拟获取京东评分"""
    return round(random.uniform(4.6, 5.0), 1)

def fetch_jd_reviews(url):
    """模拟获取京东评价数量"""
    return random.randint(1000, 50000)

def save_monitoring_data(data):
    """保存监控数据"""
    data_file = os.path.join(os.path.dirname(__file__), "../data/monitoring.json")
    
    # 加载现有数据
    if os.path.exists(data_file):
        with open(data_file, 'r', encoding='utf-8') as f:
            existing_data = json.load(f)
    else:
        existing_data = {"monitoring_data": []}
    
    # 添加新数据
    existing_data["monitoring_data"].append(data)
    
    # 保存数据
    with open(data_file, 'w', encoding='utf-8') as f:
        json.dump(existing_data, f, ensure_ascii=False, indent=2)
    
    print(f"✅ 京东数据已保存: {data['product_name']}")

def main():
    """主函数"""
    print("🛒 开始采集京东竞品数据...")
    
    config = load_config()
    
    # 过滤启用的京东监控目标
    jd_targets = [t for t in config["targets"] if t["platform"] == "jd" and t["enabled"]]
    
    if not jd_targets:
        print("⚠️ 没有启用的京东监控目标")
        return
    
    for target in jd_targets:
        print(f"📊 采集目标: {target['name']}")
        
        # 模拟数据采集
        price = fetch_jd_price(target["url"])
        sales = fetch_jd_sales(target["url"])
        rating = fetch_jd_rating(target["url"])
        reviews = fetch_jd_reviews(target["url"])
        
        # 构建数据对象
        monitoring_data = {
            "product_id": target["url"].split("/")[-1].replace(".html", "") if "/" in target["url"] else "unknown",
            "platform": "jd",
            "product_name": target["name"],
            "current_price": price,
            "sales_count": sales,
            "rating_score": rating,
            "review_count": reviews,
            "monitor_time": datetime.now().isoformat(),
            "product_url": target["url"]
        }
        
        # 保存数据
        save_monitoring_data(monitoring_data)
        
        # 添加延迟
        time.sleep(1)
    
    print("✅ 京东数据采集完成")

if __name__ == "__main__":
    main()