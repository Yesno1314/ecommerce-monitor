#!/usr/bin/env python3
# 飞书推送脚本

import json
import os
import requests

def load_config():
    """加载配置"""
    # 简化配置，实际使用时需要配置真实的webhook地址
    return {
        "feishu": {
            "enabled": False,  # 默认禁用，需要配置webhook
            "webhook_url": "https://open.feishu.cn/open-apis/bot/v2/hook/你的webhook_id"
        }
    }

def send_feishu_message(content, webhook_url):
    """发送消息到飞书"""
    try:
        # 构建消息内容
        payload = {
            "msg_type": "text",
            "content": {
                "text": content
            }
        }
        
        response = requests.post(webhook_url, json=payload, timeout=10)
        
        if response.status_code == 200:
            result = response.json()
            if result.get('code') == 0:
                return True
            else:
                print(f"❌ 飞书推送失败: {result}")
                return False
        else:
            print(f"❌ HTTP错误: {response.status_code}")
            return False
            
    except Exception as e:
        print(f"❌ 飞书推送异常: {e}")
        return False

def main():
    """主函数"""
    print("📤 开始推送日报到飞书...")
    
    config = load_config()
    
    # 检查是否启用飞书推送
    if not config["feishu"]["enabled"]:
        print("ℹ️ 飞书推送未启用，请在配置中启用并设置webhook地址")
        print("如需启用，请编辑配置文件并设置: feishu.enabled = true")
        print("webhook地址: https://open.feishu.cn/open-apis/bot/v2/hook/你的webhook_id")
        return
    
    webhook_url = config["feishu"]["webhook_url"]
    
    # 检查webhook地址是否配置
    if "你的webhook_id" in webhook_url:
        print("❌ 请先配置飞书webhook地址")
        print("1. 在飞书群中创建机器人")
        print("2. 获取webhook地址")
        print("3. 更新配置文件中的webhook_url")
        return
    
    # 查找最新的日报文件
    reports_dir = os.path.join(os.path.dirname(__file__), "../reports")
    if not os.path.exists(reports_dir):
        print("❌ 报告目录不存在")
        return
    
    report_files = [f for f in os.listdir(reports_dir) if f.startswith("daily-report") and f.endswith(".md")]
    if not report_files:
        print("❌ 没有找到日报文件")
        return
    
    # 获取最新的日报文件
    latest_report = sorted(report_files)[-1]
    report_path = os.path.join(reports_dir, latest_report)
    
    # 读取日报内容
    with open(report_path, 'r', encoding='utf-8') as f:
        report_content = f.read()
    
    # 简化消息内容（飞书消息长度限制）
    lines = report_content.split('\n')
    summary_lines = []
    
    # 提取关键信息
    for line in lines:
        if line.startswith('**监控产品:**') or line.startswith('## 📈') or line.startswith('## 📊'):
            summary_lines.append(line)
        elif line.startswith('|') and '产品' in line and '平台' in line:
            summary_lines.append(line)
        elif len(summary_lines) < 10:  # 限制消息长度
            if line.strip() and not line.startswith('#'):
                summary_lines.append(line)
    
    # 构建飞书消息
    message_content = "\n".join(summary_lines[:20])  # 限制为20行
    
    # 发送消息
    success = send_feishu_message(message_content, webhook_url)
    
    if success:
        print("✅ 日报已推送到飞书")
    else:
        print("❌ 飞书推送失败")

if __name__ == "__main__":
    main()