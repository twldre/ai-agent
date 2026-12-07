from functions.run_python_file import run_python_file

def test() -> None:
    print("--- Testing run_python_file ---")
    print("Running 'calculator', 'main.py':")
    print(run_python_file("calculator", "main.py"))
    print("Running 'calculator', 'main.py' with arguments: 3 + 5")
    print(run_python_file("calculator", "main.py", ["3 + 5"]))
    print("Running 'calculator', 'tests.py':")
    print(run_python_file("calculator", "tests.py"))
    print("Running 'calculator', '../main.py' (outside working directory):")
    print(run_python_file("calculator", "../main.py"))
    print("Running 'calculator', 'nonexistent.py' (missing file):")
    print(run_python_file("calculator", "nonexistent.py"))
    print("Running 'calculator', 'lorem.txt' (not a Python file):")
    print(run_python_file("calculator", "lorem.txt"))


if __name__ == "__main__":
    test()