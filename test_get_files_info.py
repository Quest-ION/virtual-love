# project_root/test_get_files_info.py
from functions.get_files_info import get_files_info

# Test 1: Valid directory
print("Result for current directory:")
print(get_files_info("calculator", "."))

# Test 2: Valid subdirectory
print("\nResult for 'pkg' directory:")
print(get_files_info("calculator", "pkg"))

# Test 3: Security Breach (Absolute path)
print("\nResult for '/bin' directory:")
print(get_files_info("calculator", "/bin"))

# Test 4: Security Breach (Relative path escaping)
print("\nResult for '../' directory:")
print(get_files_info("calculator", "../"))