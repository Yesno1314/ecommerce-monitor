# GitHub发布指南

## 步骤1：创建GitHub仓库

### 方法一：GitHub网页端创建
1. 登录GitHub：https://github.com
2. 点击右上角 **+** -> **New repository**
3. 填写仓库信息：
   - **Repository name**: `ecommerce-monitor`
   - **Description**: `Professional e-commerce competitive monitoring tool`
   - **Public** (推荐公开)
   - **Add a README file**: ❌ 不要勾选（我们已有README）
   - **Add .gitignore**: ❌ 不要勾选（我们已有.gitignore）
   - **Choose a license**: ❌ 不要选择（我们已有LICENSE）
4. 点击 **Create repository**

### 方法二：GitHub CLI创建（推荐）
```bash
gh repo create ecommerce-monitor --public --description "Professional e-commerce competitive monitoring tool"
```

## 步骤2：获取仓库URL

创建完成后，GitHub会显示仓库URL：
```
https://github.com/YOUR_USERNAME/ecommerce-monitor.git
```

**请将 `YOUR_USERNAME` 替换为您的GitHub用户名**

## 步骤3：配置远程仓库

```bash
# 进入项目目录
cd /home/yesno/.openclaw/workspace/skills/ecommerce-monitor

# 添加远程仓库（替换YOUR_USERNAME）
git remote add origin https://github.com/YOUR_USERNAME/ecommerce-monitor.git

# 验证远程仓库
git remote -v
```

## 步骤4：推送代码到GitHub

```bash
# 推送代码到GitHub
git push -u origin master

# 如果遇到错误，可能需要强制推送（首次推送）
git push -f origin master
```

## 步骤5：设置GitHub Pages（可选）

### 启用GitHub Pages
1. 进入仓库设置：Settings -> Pages
2. Source选择：**GitHub Actions**
3. 保存设置

### 创建GitHub Actions工作流
在 `.github/workflows/` 目录下创建 `pages.yml`：

```yaml
name: Deploy to GitHub Pages

on:
  push:
    branches: [ master ]

jobs:
  deploy:
    runs-on: ubuntu-latest
    steps:
    - uses: actions/checkout@v2
    - name: Setup Pages
      uses: actions/configure-pages@v2
    - name: Upload artifact
      uses: actions/upload-pages-artifact@v1
      with:
        path: '.'
    - name: Deploy to GitHub Pages
      uses: actions/deploy-pages@v1
```

## 步骤6：创建Release版本

### 创建第一个Release
1. 进入仓库：**Releases** -> **Draft a new release**
2. 填写版本信息：
   - **Tag version**: `v1.0.0`
   - **Release title**: `Ecommerce Monitor v1.0.0`
   - **Description**: 复制README内容
3. 点击 **Publish release**

### 使用GitHub CLI创建Release
```bash
gh release create v1.0.0 --title "Ecommerce Monitor v1.0.0" --notes "Initial release of professional e-commerce monitoring tool"
```

## 步骤7：添加项目徽章（可选）

在README.md中添加徽章：

```markdown
![GitHub release](https://img.shields.io/github/release/YOUR_USERNAME/ecommerce-monitor)
![GitHub stars](https://img.shields.io/github/stars/YOUR_USERNAME/ecommerce-monitor)
![GitHub forks](https://img.shields.io/github/forks/YOUR_USERNAME/ecommerce-monitor)
```

## 步骤8：推广项目

### 添加项目主题标签
在仓库设置中添加主题标签：
- `ecommerce`
- `monitoring`
- `python`
- `taobao`
- `jd`

### 分享到相关社区
- Python社区
- 电商开发者社区
- GitHub Trending

## 常见问题

### Q: 推送时提示认证失败
**解决方案：**
```bash
# 使用GitHub Personal Access Token
git remote set-url origin https://YOUR_USERNAME:YOUR_TOKEN@github.com/YOUR_USERNAME/ecommerce-monitor.git
```

### Q: 如何获取GitHub用户名？
**方法：**
1. 登录GitHub -> 点击右上角头像 -> Your profile
2. 查看浏览器地址栏：`https://github.com/用户名`

### Q: 如何生成Personal Access Token？
1. GitHub Settings -> Developer settings -> Personal access tokens
2. 点击 **Generate new token**
3. 选择权限范围（repo权限）
4. 复制生成的token

## 后续维护

### 更新代码流程
```bash
# 1. 修改代码
git add .
git commit -m "描述修改内容"

# 2. 推送到GitHub
git push origin master

# 3. 创建新版本（可选）
gh release create v1.0.1 --title "新版本" --notes "更新内容"
```

### 监控项目统计
定期查看：
- **Stars数量**
- **Forks数量**
- **Issues和PRs**
- **下载量统计**

---

**项目发布完成！🎉**

您的电商监控项目现在已准备好上架GitHub。按照上述步骤操作即可完成发布。