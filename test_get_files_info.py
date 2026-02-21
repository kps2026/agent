# test_get_files_info.py
from functions.get_files_info import get_files_info

def main():
    # Test 1: Current directory
    print('get_files_info("calculator", "."):', sep="")
    print("Result for current directory:")
    print(get_files_info("calculator", "."))
    print()
    
    # Test 2: pkg subdirectory
    print('get_files_info("calculator", "pkg"):', sep="")
    print("Result for 'pkg' directory:")
    print(get_files_info("calculator", "pkg"))
    print()
    
    # Test 3: /bin (outside working directory)
    print('get_files_info("calculator", "/bin"):', sep="")
    print("Result for '/bin' directory:")
    print("   ", get_files_info("calculator", "/bin"))
    print()
    
    # Test 4: ../ (parent directory, outside working directory)
    print('get_files_info("calculator", "../"):', sep="")
    print("Result for '../' directory:")
    print("   ", get_files_info("calculator", "../"))

if __name__ == "__main__":
    main()