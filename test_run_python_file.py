# test_run_python_file.py

from functions.run_python_file import run_python_file

def main():
    # Test 1: Run main.py without arguments (usage instructions)
    print('run_python_file("calculator", "main.py"):')
    print("Result:")
    result = run_python_file("calculator", "main.py")
    print(result)
    print()
    print("-" * 80)
    print()
    
    # Test 2: Run main.py with arguments (calculate 3 + 5)
    print('run_python_file("calculator", "main.py", ["3 + 5"]):')
    print("Result:")
    result = run_python_file("calculator", "main.py", ["3 + 5"])
    print(result)
    print()
    print("-" * 80)
    print()
    
    # Test 3: Run tests.py (should pass all tests)
    print('run_python_file("calculator", "tests.py"):')
    print("Result:")
    result = run_python_file("calculator", "tests.py")
    print(result)
    print()
    print("-" * 80)
    print()
    
    # Test 4: Try to run file outside working directory (should fail)
    print('run_python_file("calculator", "../main.py"):')
    print("Result:")
    result = run_python_file("calculator", "../main.py")
    print(result)
    print()
    print("-" * 80)
    print()
    
    # Test 5: Try to run non-existent file (should fail)
    print('run_python_file("calculator", "nonexistent.py"):')
    print("Result:")
    result = run_python_file("calculator", "nonexistent.py")
    print(result)
    print()
    print("-" * 80)
    print()
    
    # Test 6: Try to run non-Python file (should fail)
    print('run_python_file("calculator", "lorem.txt"):')
    print("Result:")
    result = run_python_file("calculator", "lorem.txt")
    print(result)

if __name__ == "__main__":
    main()