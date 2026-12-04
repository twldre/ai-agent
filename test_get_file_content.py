from functions.get_file_content import get_file_content

def test() -> None:
    result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(result)}")
    print(f"lorem.txt truncated: {'truncated' in result}")

    for item in ["main.py", "pkg/calculator.py", "/bin/cat", "pkg/does_not_exist.py"]:
        result = get_file_content("calculator", item)
        print(result)

if __name__ == "__main__":
    test()