import sys

def main():
    if len(sys.argv) < 2:
        print("Usage: python puzzle1.py <filename>")
        return

    count = 0
    with open(sys.argv[1], "r") as f:
        for line in f:
            row = list(line.strip())
            print(row)

            # start with the shortest possible pattern length and go up
            for patternLen in range(1, len(row) + 1):
                print(f"let's try pattern length {patternLen}")
                uniqueCharsPerCol = [set() for _ in range(patternLen)]
                for col in range(len(row)):
                    if row[col] != '?':
                        uniqueCharsPerCol[col % patternLen].add(row[col])
                        print(f"added {row[col]} to column {col % patternLen}")

                matches = True
                for uniqueInThisCol in uniqueCharsPerCol:
                    # if the set length for each column is a match, we have a winner
                    if len(uniqueInThisCol) > 1:
                        matches = False
                        break

                if matches:
                    count += patternLen
                    print(f"pattern of length {patternLen} will work")
                    print(uniqueCharsPerCol)
                    print("\n")
                    break

    print(count)



if __name__ == "__main__":
    main()
