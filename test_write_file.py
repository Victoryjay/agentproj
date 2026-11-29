from functions.write_file import write_file

def main():
    cases = [
        ("lorem.txt", "wait, this isn't lorem ipsum"),
        ("pkg/morelorem.txt", "lorem ipsum dolor sit amet"),
        ("/tmp/temp.txt", "this should not be allowed"),
    ]

    for file_path, content in cases:
        result = write_file("calculator", file_path, content)
        print(f'write_file("calculator", "{file_path}", "{content}") -> {result}')


if __name__ == "__main__":
    main()