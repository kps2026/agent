# test_write_file.py

from functions.write_file import write_file
from functions.get_file_content import get_file_content

def main():
    # Test 1: Overwrite existing file (lorem.txt)
    print('write_file("calculator", "lorem.txt", "wait, this isn\'t lorem ipsum"):')
    result = write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum")
    print("Result:")
    print("   ", result)
    
    # Verify it worked by reading the file
    print("Verifying by reading file:")
    content = get_file_content("calculator", "lorem.txt")
    print("   ", content)
    print()
    
    # Test 2: Write to new file in subdirectory
    print('write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"):')
    result = write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet")
    print("Result:")
    print("   ", result)
    
    # Verify it worked
    print("Verifying by reading file:")
    content = get_file_content("calculator", "pkg/morelorem.txt")
    print("   ", content)
    print()
    
    # Test 3: Attempt to write outside working directory (should fail)
    print('write_file("calculator", "/tmp/temp.txt", "this should not be allowed"):')
    result = write_file("calculator", "/tmp/temp.txt", "this should not be allowed")
    print("Result:")
    print("   ", result)
    print()
    
    # Test 4: Try to write to a directory (should fail)
    print('write_file("calculator", "pkg", "trying to write to a directory"):')
    result = write_file("calculator", "pkg", "trying to write to a directory")
    print("Result:")
    print("   ", result)
    print()
    
    # Test 5: Write to new nested directory that doesn't exist yet
    print('write_file("calculator", "new_dir/subdir/test.txt", "creating nested dirs"):')
    result = write_file("calculator", "new_dir/subdir/test.txt", "creating nested dirs")
    print("Result:")
    print("   ", result)
    
    # Verify it worked
    print("Verifying by reading file:")
    content = get_file_content("calculator", "new_dir/subdir/test.txt")
    print("   ", content)

if __name__ == "__main__":
    main()