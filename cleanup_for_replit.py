#!/usr/bin/env python3
"""
Cleanup script to prepare the bot for Replit deployment
Removes unnecessary files and optimizes the project structure
"""

import os
import shutil
from pathlib import Path

def cleanup_files():
    """Remove unnecessary files for Replit deployment"""
    
    # Current directory
    project_dir = Path(__file__).parent
    
    print("🧹 Cleaning up project for Replit deployment...")
    
    # Files to remove (exact matches)
    files_to_remove = [
        "confessions.db",
        "confessions.db.backup", 
        "confession_bot.db",
        "db.sqlite",
        "final_backup_20250901_044309.db",
        "your_database_file.db",
        "deployment_backup.json",
        "start_bot.bat",
        ".env",  # Remove .env file - use Replit secrets instead
        "render.yaml",  # Render-specific config
        "Procfile",  # Render/Heroku specific
        "cleanup_for_deploy.py",  # Render cleanup script
        "deploy_setup.py",  # Deployment setup script
        "bot_web.py"  # Web wrapper not needed for Replit
    ]
    
    # Pattern-based files to remove
    patterns_to_remove = [
        "test_*.py",
        "*_test.py", 
        "*_migration.py",
        "setup_*.py",
        "fix_*.py",
        "check_*.py",
        "debug_*.py",
        "verify_*.py",
        "prepare_*.py",
        "reset_*.py",
        "add_post_number_migration.py",
        "RENDER_*.md",  # Render-specific docs
        "DEPLOYMENT_*.md",  # Old deployment docs
        "IMPLEMENTATION_*.md",  # Development docs
        "APPROVAL_*.md",  # Development docs
        "CONTACT_*.md"  # Development docs
    ]
    
    # Directories to remove
    dirs_to_remove = [
        "logs",
        "backups", 
        "__pycache__"
    ]
    
    removed_count = 0
    
    # Remove specific files
    for filename in files_to_remove:
        file_path = project_dir / filename
        if file_path.exists():
            try:
                file_path.unlink()
                print(f"  ❌ Removed: {filename}")
                removed_count += 1
            except Exception as e:
                print(f"  ⚠️  Could not remove {filename}: {e}")
    
    # Remove pattern-based files
    for pattern in patterns_to_remove:
        for file_path in project_dir.glob(pattern):
            if file_path.is_file():
                try:
                    file_path.unlink()
                    print(f"  ❌ Removed: {file_path.name}")
                    removed_count += 1
                except Exception as e:
                    print(f"  ⚠️  Could not remove {file_path.name}: {e}")
    
    # Remove directories
    for dirname in dirs_to_remove:
        dir_path = project_dir / dirname
        if dir_path.exists() and dir_path.is_dir():
            try:
                shutil.rmtree(dir_path)
                print(f"  📁❌ Removed directory: {dirname}")
                removed_count += 1
            except Exception as e:
                print(f"  ⚠️  Could not remove directory {dirname}: {e}")
    
    print(f"\n✅ Cleanup complete! Removed {removed_count} items.")
    print("\n📁 Remaining files optimized for Replit deployment:")
    
    # Show remaining Python files
    python_files = list(project_dir.glob("*.py"))
    for py_file in sorted(python_files):
        if py_file.name not in ["cleanup_for_replit.py", "cleanup_for_deploy.py"]:
            print(f"  📄 {py_file.name}")

def create_gitignore_replit():
    """Create a Replit-optimized .gitignore"""
    project_dir = Path(__file__).parent
    gitignore_path = project_dir / ".gitignore"
    
    gitignore_content = """# Environment files (use Replit secrets instead)
.env
.env.local
.env.production
.env.staging

# Database files (will be created by Replit)
*.db
*.sqlite
*.sqlite3

# Log files (will be created by Replit)
*.log
logs/

# Backup files
backups/
deployment_backup.json

# Python cache
__pycache__/
*.pyc
*.pyo
*.pyd
.Python

# Virtual environment (not needed in Replit)
venv/
env/
ENV/

# IDE files
.vscode/
.idea/
*.swp
*.swo

# OS files
.DS_Store
Thumbs.db

# Development and test files
test_*.py
*_test.py
*_migration.py
setup_*.py
fix_*.py
check_*.py
debug_*.py
verify_*.py
prepare_*.py
reset_*.py
cleanup_*.py

# Deployment files for other platforms
render.yaml
Procfile
bot_web.py
deploy_setup.py

# Documentation (keep only essential)
*.md
!README.md
!REPLIT_DEPLOYMENT.md

# Temporary files
temp/
tmp/
exports/
"""
    
    with open(gitignore_path, 'w') as f:
        f.write(gitignore_content)
    
    print("📝 Updated .gitignore for Replit deployment")

def show_next_steps():
    """Show the next steps for Replit deployment"""
    
    print(f"\n🚀 Ready for Replit Deployment!")
    print("=" * 40)
    print(f"📁 Your bot files are prepared for Replit")
    print(f"📝 Follow the REPLIT_DEPLOYMENT.md for complete instructions")
    print()
    print(f"🔑 Required Replit Secrets:")
    print(f"   • BOT_TOKEN - Your bot token from @BotFather")
    print(f"   • CHANNEL_ID - Your channel ID (negative number)")
    print(f"   • BOT_USERNAME - Your bot username (without @)")
    print(f"   • ADMIN_ID_1 - Your Telegram user ID")
    print()
    print(f"📋 Deployment Steps:")
    print(f"   1. Upload all files to Replit project")
    print(f"   2. Set environment variables in Replit Secrets")
    print(f"   3. Click 'Run' button")
    print(f"   4. Test your bot!")
    print()
    print(f"💡 Tip: Replit automatically installs dependencies from requirements.txt")

if __name__ == "__main__":
    print("🔧 Preparing Bot for Replit Deployment")
    print("=" * 45)
    
    cleanup_files()
    create_gitignore_replit()
    
    print("\n" + "=" * 50)
    print("✅ Project is ready for Replit deployment!")
    
    show_next_steps()
