# test_get_file_content.py

from functions.get_file_content import get_file_content
from config import MAX_FILE_CHARS

def main():
    # Test 1: Lorem ipsum (truncation test)
    print('get_file_content("calculator", "lorem.txt"):')
    print("Result for lorem.txt:")
    content = get_file_content("calculator", "lorem.txt")
    print(f"  Content length: {len(content)} characters")
    if "[...File" in content:
        print("  ✓ File was properly truncated")
        # Print last 100 chars to see truncation message
        print(f"  Last 100 chars: ...{content[-100:]}")
    else:
        print("  ✗ File was NOT truncated (might be too short)")
    print()
    
    # Test 2: main.py
    print('get_file_content("calculator", "main.py"):')
    print("Result for main.py:")
    content = get_file_content("calculator", "main.py")
    print(content)
    print()
    
    # Test 3: pkg/calculator.py
    print('get_file_content("calculator", "pkg/calculator.py"):')
    print("Result for pkg/calculator.py:")
    content = get_file_content("calculator", "pkg/calculator.py")
    print(content)
    print()
    
    # Test 4: /bin/cat (outside working directory)
    print('get_file_content("calculator", "/bin/cat"):')
    print("Result for /bin/cat:")
    print("   ", get_file_content("calculator", "/bin/cat"))
    print()
    
    # Test 5: Non-existent file
    print('get_file_content("calculator", "pkg/does_not_exist.py"):')
    print("Result for pkg/does_not_exist.py:")
    print("   ", get_file_content("calculator", "pkg/does_not_exist.py"))

if __name__ == "__main__":
    main()