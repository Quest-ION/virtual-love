from functions.get_file_content import get_file_content

# Case A: The big file (We only print the stats)
print("--- Testing: lorem.txt ---")
lorem = get_file_content("calculator", "lorem.txt")
print(f"Length: {len(lorem)}")
print(f"Snippet: {lorem[-100:]}\n")

# Case B: The small files (We print the full content)
# Ensure "lorem.txt" is NOT in this list!
small_files = [
    ("calculator", "main.py"),
    ("calculator", "pkg/calculator.py"),
    ("calculator", "/bin/cat"),
    ("calculator", "pkg/does_not_exist.py")
]

for working_dir, path in small_files:
    print(f"--- Testing: {path} ---")
    print(get_file_content(working_dir, path))
    print("-" * 20)