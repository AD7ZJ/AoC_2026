import sys


def main():
    if len(sys.argv) < 2:
        print("Usage: python puzzle2.py <filename>")
        return

    # turn the file into numbers
    numbers = []
    with open(sys.argv[1], "r") as f:
        for line in f:
            num = int(line.strip())
            numbers.append(num)

    # count the ocurrances using a dictonary
    ocurrances = {}
    for num in numbers:
        ocurrances[num] = ocurrances.get(num, 0) + 1

    sortedOcurrances = sorted(ocurrances, key=ocurrances.get, reverse=False)[:3]

    print(sortedOcurrances)
    print(sortedOcurrances[0] * sortedOcurrances[1] * sortedOcurrances[2])


if __name__ == "__main__":
    main()
