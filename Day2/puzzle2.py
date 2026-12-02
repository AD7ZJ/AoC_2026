import sys

pattern = list("roygbv")
distanceDict = {"r": 0, "v": 1, "b": 2, "g": 3, "y": 4, "o": 5}


def distanceTo(start: str, instruction: str):
    begin = pattern.index(start)
    end = pattern.index(instruction)
    if end > begin:
        return end - begin
    else:
        return (len(pattern) - begin) + end


def main():
    if len(sys.argv) < 2:
        print("Usage: python puzzle1.py <filename>")
        return

    with open(sys.argv[1], "r") as f:
        line = f.readline().strip()
        program = list(line)

        program.sort(key=lambda char: distanceDict[char])

        print(program)

        cursor = 0
        for instruction in program:
            start = pattern[cursor % len(pattern)]
            dist = distanceTo(start, instruction)
            print(f"distance from {start} to {instruction} is {dist}")
            cursor += dist

        print(cursor)


if __name__ == "__main__":
    main()
