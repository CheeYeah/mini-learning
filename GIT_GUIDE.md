# Git版本控制指南

## 初始化Git仓库

如果这是一个新项目，请按以下步骤初始化Git仓库：

```bash
# 1. 初始化Git仓库
git init

# 2. 添加所有文件（.gitignore会自动排除敏感文件）
git add .

# 3. 创建初始提交
git commit -m "初始提交: AI自动学习助手项目"

# 4. 添加远程仓库（可选）
git remote add origin <your-repository-url>

# 5. 推送到远程仓库（可选）
git push -u origin main
```

## 重要安全提醒

### 🔒 敏感信息保护

以下文件包含敏感信息，**绝对不要**提交到Git：

- `.env` - 包含API密钥和配置
- `data/` - 可能包含用户数据
- `logs/` - 包含运行日志
- `venv/` 和 `venv_system/` - 虚拟环境

### ✅ 安全检查清单

在每次提交前，请确认：

1. **检查暂存区**：
   ```bash
   git status
   ```

2. **查看即将提交的内容**：
   ```bash
   git diff --cached
   ```

3. **确认没有敏感信息**：
   - 没有API密钥
   - 没有密码
   - 没有个人数据

### 🚨 如果意外提交了敏感信息

如果不小心提交了敏感信息：

1. **立即从历史中移除**：
   ```bash
   # 移除最后一次提交（如果还没推送）
   git reset --hard HEAD~1
   
   # 或者修改最后一次提交
   git commit --amend
   ```

2. **如果已经推送到远程**：
   ```bash
   # 强制推送（危险操作，谨慎使用）
   git push --force-with-lease
   ```

3. **更换泄露的密钥**：
   - 立即更换所有泄露的API密钥
   - 更新相关服务的访问权限

## 推荐的Git工作流

### 日常开发

```bash
# 1. 查看状态
git status

# 2. 添加修改的文件
git add <filename>
# 或添加所有修改
git add .

# 3. 提交更改
git commit -m "描述性的提交信息"

# 4. 推送到远程（如果有）
git push
```

### 分支管理

```bash
# 创建新功能分支
git checkout -b feature/new-feature

# 切换分支
git checkout main

# 合并分支
git merge feature/new-feature

# 删除已合并的分支
git branch -d feature/new-feature
```

## 提交信息规范

使用清晰的提交信息：

```
类型: 简短描述

详细描述（可选）

类型包括：
- feat: 新功能
- fix: 修复bug
- docs: 文档更新
- style: 代码格式调整
- refactor: 代码重构
- test: 测试相关
- chore: 构建过程或辅助工具的变动
```

### 示例：

```bash
git commit -m "feat: 添加AI配置窗口"
git commit -m "fix: 修复浏览器初始化问题"
git commit -m "docs: 更新使用指南"
```

## 文件恢复

如果需要恢复被.gitignore忽略的文件：

```bash
# 查看被忽略的文件
git status --ignored

# 强制添加被忽略的文件（不推荐）
git add -f <filename>
```

## 最佳实践

1. **定期提交**：小而频繁的提交比大的提交更好
2. **有意义的提交信息**：让其他人（包括未来的你）能理解更改
3. **测试后提交**：确保代码能正常运行
4. **保护敏感信息**：永远不要提交密钥、密码等敏感信息
5. **使用分支**：为新功能或修复创建单独的分支

---

**记住**：一旦信息被提交到Git历史中，就很难完全删除。预防胜于治疗！