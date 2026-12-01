from functions.run_python_file import run_python_file

def main():
    cases = [
        ("main.py", None, "Result for 'main.py' (no args):"),
        ("main.py", ["3 + 5"], "Result for 'main.py' with ['3 + 5']:"),
        ("tests.py", None, "Result for 'tests.py':"),
        ("../main.py", None, "Result for '../main.py':"),
        ("nonexistent.py", None, "Result for 'nonexistent.py':"),
        ("lorem.txt", None, "Result for 'lorem.txt':"),
    ]

    for file_path, args, header in cases:
        result = run_python_file("calculator", file_path, args)
        print(header)
        print(result)


if __name__ == "__main__":
    main()