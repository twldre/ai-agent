from functions.get_files_info import get_files_info

def test() -> None:
    for item in [".", "pkg", "/bin", "../"]:
        if item == ".":
            print("Result for current directory:")
            print(get_files_info("calculator", "."))
            continue
        print(f"Result for '{item}' directory")
        print(get_files_info("calculator", item))

if __name__ == "__main__":
    test()