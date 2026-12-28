# Approach: split each line on the double-quote character.
# The pieces alternate between text outside quotes and text inside quotes,
# starting outside. The field count is therefore one plus the number of
# commas in the even-indexed pieces, counted with the fast bytes count method.
# Splitting the raw bytes on LF only (never splitlines) keeps every other separator character inside its line, and a doubled double-quote produces an empty inside piece, which leaves the outside/inside alternation unchanged.
import os


def count_fields(line):
    pieces = line.split(b'"')
    count = 1
    for index in range(0, len(pieces), 2):
        count += pieces[index].count(b",")
    return count


def main():
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    name = next(f for f in os.listdir(input_dir) if f.endswith(".in"))
    with open(os.path.join(input_dir, name), "rb") as handle:
        data = handle.read()
    lines = data.split(b"\n")
    if lines and lines[-1] == b"":
        lines.pop()
    out = [str(count_fields(line)) for line in lines]
    with open(os.path.join(output_dir, name[:-3] + ".out"), "w") as handle:
        handle.write("\n".join(out) + "\n")


main()
