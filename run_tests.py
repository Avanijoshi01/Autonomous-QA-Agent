"""
Test runner for generated Selenium scripts.
Usage: python run_tests.py <test_script.py>
"""

import sys
import subprocess
import os
from pathlib import Path


def run_selenium_test(script_path: str):
    """Run a Selenium test script."""
    if not os.path.exists(script_path):
        print(f"❌ Error: Script not found: {script_path}")
        return False
    
    print(f"🚀 Running test: {script_path}")
    print("=" * 60)
    
    try:
        result = subprocess.run(
            [sys.executable, script_path],
            capture_output=True,
            text=True,
            timeout=60
        )
        
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        
        if result.returncode == 0:
            print("=" * 60)
            print("✅ Test passed successfully!")
            return True
        else:
            print("=" * 60)
            print("❌ Test failed!")
            return False
    
    except subprocess.TimeoutExpired:
        print("❌ Test timed out after 60 seconds")
        return False
    except Exception as e:
        print(f"❌ Error running test: {str(e)}")
        return False


def main():
    """Main function."""
    if len(sys.argv) < 2:
        print("Usage: python run_tests.py <test_script.py>")
        print("\nExample:")
        print("  python run_tests.py examples/sample_generated_test.py")
        sys.exit(1)
    
    script_path = sys.argv[1]
    success = run_selenium_test(script_path)
    
    sys.exit(0 if success else 1)


if __name__ == "__main__":
    main()
