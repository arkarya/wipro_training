def open_file(file):
    with open(file, "r") as f:
        return f.readlines()

def write_file(file, lines):
    with open(file, "w") as f:
        f.writelines(lines)

def distinct_lines(lines):
    seen = set()
    distinct = []
    for line in lines:
        if line not in seen:
            line_stripped = line.rstrip("\n")
            seen.add(line_stripped)
            distinct.append(line)
    return distinct


def main():
    source_file = input("Enter source name: ")
    lines = open_file(source_file)
    print(lines)
    distinct_line = distinct_lines(lines)
    print(distinct_line)

    destination_file = input("Enter destination name: ")
    write_file(destination_file, distinct_line)


if __name__ == "__main__":
    main()