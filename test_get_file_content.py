from functions.get_file_content import get_file_content

def main():
    lorem_result = get_file_content("calculator", "lorem.txt")
    print(f"lorem.txt length: {len(lorem_result)}")
    print(f"lorem.txt truncated: {'truncated' in lorem_result}")

    cases = [
        ("main.py", "Result for 'main.py':"),
        ("pkg/calculator.py", "Result for 'pkg/calculator.py':"),
        ("/bin/cat", "Result for '/bin/cat':"),
        ("pkg/does_not_exist.py", "Result for 'pkg/does_not_exist.py':"),
    ]

    for file_path, header in cases:
        result = get_file_content("calculator", file_path)
        print(header)
        print(result)


if __name__ == "__main__":
    main()