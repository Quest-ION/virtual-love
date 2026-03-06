from functions.write_file import write_file

# Test 1: 
print("--- Overwrite lorem.txt ---")
print(write_file("calculator", "lorem.txt", "wait, this isn't lorem ipsum"))

# Test 2: 
print("--- Write to pkg/morelorem.txt ---")
print(write_file("calculator", "pkg/morelorem.txt", "lorem ipsum dolor sit amet"))

# Test 3:
print("--- Write to /tmp/temp.txt ---")
print(write_file("calculator", "/tmp/temp.txt", "this should not be allowed"))
