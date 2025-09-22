"""
Git安全检查脚本 - 确保敏感信息不会被提交
"""
import os
import subprocess
from pathlib import Path

def check_git_status():
    """检查Git状态"""
    try:
        # 检查是否是Git仓库
        result = subprocess.run(['git', 'status'], 
                              capture_output=True, text=True, cwd='.')
        if result.returncode != 0:
            print("❌ 当前目录不是Git仓库")
            print("💡 运行 'git init' 来初始化Git仓库")
            return False
        
        print("✅ Git仓库状态正常")
        return True
    except FileNotFoundError:
        print("❌ Git未安装")
        return False

def check_sensitive_files():
    """检查敏感文件是否被正确忽略"""
    sensitive_files = [
        '.env',
        'data/',
        'logs/',
        'venv/',
        'venv_system/',
        '*.log',
        'config.json'
    ]
    
    print("\n🔍 检查敏感文件保护状态:")
    
    for file_pattern in sensitive_files:
        file_path = Path(file_pattern.rstrip('/'))
        
        if file_path.exists():
            # 检查文件是否被Git忽略
            try:
                result = subprocess.run(['git', 'check-ignore', str(file_path)], 
                                      capture_output=True, text=True)
                if result.returncode == 0:
                    print(f"✅ {file_pattern} - 已被忽略")
                else:
                    print(f"⚠️  {file_pattern} - 未被忽略（可能会被提交）")
            except:
                print(f"❓ {file_pattern} - 无法检查忽略状态")
        else:
            print(f"➖ {file_pattern} - 文件不存在")

def check_staged_files():
    """检查暂存区是否有敏感文件"""
    try:
        result = subprocess.run(['git', 'diff', '--cached', '--name-only'], 
                              capture_output=True, text=True)
        
        if result.returncode == 0:
            staged_files = result.stdout.strip().split('\n') if result.stdout.strip() else []
            
            if not staged_files:
                print("\n✅ 暂存区为空")
                return True
            
            print(f"\n📋 暂存区文件 ({len(staged_files)} 个):")
            
            dangerous_patterns = ['.env', '.log', 'config.json', 'data/', 'venv/']
            # .env.example 是安全的，不包含真实密钥
            safe_patterns = ['.env.example']
            has_sensitive = False
            
            for file in staged_files:
                is_safe = any(pattern in file for pattern in safe_patterns)
                is_sensitive = any(pattern in file for pattern in dangerous_patterns) and not is_safe
                if is_sensitive:
                    print(f"🚨 {file} - 敏感文件！")
                    has_sensitive = True
                else:
                    print(f"✅ {file}")
            
            if has_sensitive:
                print("\n⚠️  警告：暂存区包含敏感文件！")
                print("建议运行：git reset HEAD <filename> 来取消暂存")
                return False
            else:
                print("\n✅ 暂存区文件安全")
                return True
        
    except Exception as e:
        print(f"\n❌ 检查暂存区失败: {e}")
        return False

def check_gitignore():
    """检查.gitignore文件"""
    gitignore_path = Path('.gitignore')
    
    if not gitignore_path.exists():
        print("\n❌ .gitignore文件不存在")
        print("💡 建议创建.gitignore文件来保护敏感信息")
        return False
    
    print("\n✅ .gitignore文件存在")
    
    # 检查关键忽略规则
    with open(gitignore_path, 'r', encoding='utf-8') as f:
        content = f.read()
    
    required_patterns = ['.env', 'venv/', 'logs/', '*.log', 'data/']
    missing_patterns = []
    
    for pattern in required_patterns:
        if pattern not in content:
            missing_patterns.append(pattern)
    
    if missing_patterns:
        print(f"⚠️  .gitignore缺少以下重要规则: {', '.join(missing_patterns)}")
        return False
    else:
        print("✅ .gitignore包含所有重要的忽略规则")
        return True

def main():
    print("🔒 Git安全检查")
    print("=" * 50)
    
    # 检查Git状态
    if not check_git_status():
        return
    
    # 检查.gitignore
    check_gitignore()
    
    # 检查敏感文件
    check_sensitive_files()
    
    # 检查暂存区
    check_staged_files()
    
    print("\n" + "=" * 50)
    print("💡 安全提醒:")
    print("1. 永远不要提交.env文件")
    print("2. 提交前检查暂存区: git status")
    print("3. 查看即将提交的内容: git diff --cached")
    print("4. 如果意外提交敏感信息，立即撤销并更换密钥")

if __name__ == "__main__":
    main()