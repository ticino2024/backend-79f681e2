"""Script to verify project setup and dependencies."""

import sys
import importlib
from pathlib import Path

# Add parent directory to path
sys.path.insert(0, str(Path(__file__).parent.parent))


def check_python_version():
    """Check Python version."""
    version = sys.version_info
    print(f"✓ Python {version.major}.{version.minor}.{version.micro}")
    if version.major < 3 or (version.major == 3 and version.minor < 11):
        print("⚠️  Warning: Python 3.11+ recommended")
        return False
    return True


def check_dependencies():
    """Check if required dependencies are installed."""
    required_packages = [
        "fastapi",
        "uvicorn",
        "sqlalchemy",
        "asyncpg",
        "alembic",
        "pydantic",
        "pydantic_settings",
        "jose",
        "passlib",
        "redis",
        "pytest",
        "httpx",
    ]
    
    missing = []
    for package in required_packages:
        try:
            # Special case for some packages
            if package == "jose":
                importlib.import_module("jose")
            elif package == "pydantic_settings":
                importlib.import_module("pydantic_settings")
            else:
                importlib.import_module(package)
            print(f"✓ {package}")
        except ImportError:
            print(f"✗ {package} - NOT INSTALLED")
            missing.append(package)
    
    return len(missing) == 0, missing


def check_project_structure():
    """Check if project structure is correct."""
    required_dirs = [
        "app",
        "app/api",
        "app/api/routes",
        "app/api/routes/v1",
        "app/core",
        "app/db",
        "app/db/models",
        "app/schemas",
        "app/services",
        "app/repositories",
        "tests",
        "alembic",
        "alembic/versions",
        "scripts",
    ]
    
    required_files = [
        "app/main.py",
        "app/core/config.py",
        "app/core/security.py",
        "app/db/base.py",
        "app/db/session.py",
        "requirements.txt",
        "docker-compose.yml",
        "Dockerfile",
        ".env",
        "README.md",
    ]
    
    all_exist = True
    
    print("\nChecking directories...")
    for dir_path in required_dirs:
        if Path(dir_path).exists():
            print(f"✓ {dir_path}")
        else:
            print(f"✗ {dir_path} - MISSING")
            all_exist = False
    
    print("\nChecking files...")
    for file_path in required_files:
        if Path(file_path).exists():
            print(f"✓ {file_path}")
        else:
            print(f"✗ {file_path} - MISSING")
            all_exist = False
    
    return all_exist


def check_env_file():
    """Check if .env file is properly configured."""
    env_file = Path(".env")
    if not env_file.exists():
        print("✗ .env file not found")
        return False
    
    required_vars = [
        "DATABASE_URL",
        "SECRET_KEY",
        "ALGORITHM",
    ]
    
    with open(env_file) as f:
        content = f.read()
        
    missing = []
    for var in required_vars:
        if var not in content:
            missing.append(var)
    
    if missing:
        print(f"✗ Missing environment variables: {', '.join(missing)}")
        return False
    
    print("✓ .env file configured")
    return True


def main():
    """Run all checks."""
    print("=" * 60)
    print("FastAPI Project Setup Verification")
    print("=" * 60)
    
    print("\n1. Checking Python version...")
    python_ok = check_python_version()
    
    print("\n2. Checking dependencies...")
    deps_ok, missing = check_dependencies()
    
    print("\n3. Checking project structure...")
    structure_ok = check_project_structure()
    
    print("\n4. Checking environment configuration...")
    env_ok = check_env_file()
    
    print("\n" + "=" * 60)
    print("Verification Summary")
    print("=" * 60)
    
    checks = [
        ("Python Version", python_ok),
        ("Dependencies", deps_ok),
        ("Project Structure", structure_ok),
        ("Environment Config", env_ok),
    ]
    
    all_passed = all(result for _, result in checks)
    
    for check_name, result in checks:
        status = "✓ PASS" if result else "✗ FAIL"
        print(f"{check_name}: {status}")
    
    print("=" * 60)
    
    if all_passed:
        print("\n✅ All checks passed! Project is ready.")
        print("\nNext steps:")
        print("1. Run database migrations: alembic upgrade head")
        print("2. Start the application: uvicorn app.main:app --reload")
        print("3. Visit: http://localhost:8000/docs")
    else:
        print("\n⚠️  Some checks failed. Please fix the issues above.")
        if not deps_ok:
            print("\nTo install missing dependencies:")
            print("pip install -r requirements.txt")
    
    print()
    return 0 if all_passed else 1


if __name__ == "__main__":
    sys.exit(main())
