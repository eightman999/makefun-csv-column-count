import os

QUOTE_BYTE = 34
COMMA_BYTE = 44


def count_fields(line):
    fields = 1
    inside_quotes = False

    for byte in line:
        if byte == QUOTE_BYTE:
            inside_quotes = not inside_quotes
        elif byte == COMMA_BYTE and not inside_quotes:
            fields += 1

    return fields


def read_input(input_dir):
    input_name = next(f for f in os.listdir(input_dir) if f.endswith(".in"))
    input_path = os.path.join(input_dir, input_name)
    with open(input_path, "rb") as input_file:
        return input_name, input_file.read()


def write_output(output_dir, input_name, lines):
    output_name = input_name[:-3] + ".out"
    output_path = os.path.join(output_dir, output_name)
    contents = "\n".join(str(count_fields(line)) for line in lines) + "\n"
    with open(output_path, "w") as output_file:
        output_file.write(contents)


def split_input_lines(data):
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    return lines


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

    input_name, data = read_input(input_dir)
    lines = split_input_lines(data)

    write_output(output_dir, input_name, lines)


main()
