# GitHub Personal Access Token 获取指南

## 步骤1：生成Personal Access Token

1. **登录GitHub**：https://github.com
2. **进入设置**：右上角头像 → Settings
3. **开发者设置**：左侧菜单 → Developer settings
4. **Personal access tokens**：选择 → Tokens (classic)
5. **生成新token**：点击 **Generate new token** → **Generate new token (classic)**

## 步骤2：设置token权限

**选择以下权限：**
- ✅ **repo** (全部权限)
- ✅ **workflow** (工作流权限)
- ✅ **read:org** (读取组织信息)

**Token名称**：`ecommerce-monitor-push`
**有效期**：建议选择90天或1年

## 步骤3：复制token

**重要：** token只显示一次，请立即复制保存！

## 步骤4：使用token推送代码

### 方法一：命令行认证
```bash
cd /home/yesno/.openclaw/workspace/skills/ecommerce-monitor

# 设置远程仓库URL（包含token）
git remote set-url origin https://Yesno1314:YOUR_TOKEN@github.com/Yesno1314/ecommerce-monitor.git

# 推送代码
git push -u origin master
```

### 方法二：GitHub CLI认证
```bash
# 使用token登录
gh auth login --with-token < token-file.txt

# 创建仓库
gh repo create ecommerce-monitor --public --description "Professional e-commerce competitive monitoring tool"

# 推送代码
git push -u origin master
```

## 步骤5：安全存储token

**不要将token保存在代码中！** 使用以下方式：

### 环境变量方式
```bash
# 设置环境变量
export GITHUB_TOKEN="your_token_here"

# 使用环境变量
git remote set-url origin https://Yesno1314:$GITHUB_TOKEN@github.com/Yesno1314/ecommerce-monitor.git
```

### Git凭据存储
```bash
# 配置Git凭据存储
git config --global credential.helper store

# 首次推送时会保存凭据
git push origin master
```

## 安全注意事项

- 🔒 **不要将token提交到Git**
- 🔒 **不要在公共场合显示token**
- 🔒 **定期更新token**
- 🔒 **使用最小权限原则**

## 故障排除

### Q: token无效
- 检查token是否过期
- 验证权限是否正确
- 重新生成token

### Q: 推送失败
- 检查网络连接
- 验证仓库URL
- 确认仓库是否存在

---

**请先生成GitHub Personal Access Token，然后将token告诉我，我就可以帮您完成代码推送！**