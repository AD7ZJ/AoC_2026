import sys
import re
from collections import deque

def CalcValue(startingValue: int, op: str) -> int:
    RE_NUMBER = re.compile(r"^(\d+)$")
    RE_MULTBY = re.compile(r"^\*(\d+)$")
    RE_DIVBY = re.compile(r"^\/(\d+)")
    RE_REPLACE = re.compile(r"^(\d+)->(\d+)")
    RE_OCTAL = re.compile(r"^oct")
    RE_BKSP = re.compile(r"^bksp")

    if m := RE_NUMBER.search(op):
        #print("adding")
        return int(str(startingValue) + m.group(1))
    elif m := RE_MULTBY.search(op):
        #print("mult")
        return startingValue * int(m.group(1))
    elif m := RE_DIVBY.search(op):
        #print("div")
        return startingValue // int(m.group(1))
    elif m := RE_REPLACE.search(op):
        #print(f"group 1: {m.group(1)} group 2: {m.group(2)}")
        return int(str(startingValue).replace(m.group(1), m.group(2)))
    elif m := RE_OCTAL.search(op):
        #print("octal")
        return int(oct(startingValue)[2:])
    elif m := RE_BKSP.search(op):
        #print("backspace")
        return startingValue // 10
    else:
        return 0

def main():
    if len(sys.argv) < 2:
        print("Usage: python puzzle1.py <filename>")
        return

    with open(sys.argv[1], "r") as f:
        line = f.readline().strip()
        # get a list of the operations without their square brackets ['9', '*9', '/2', '1->9', 'oct', 'bksp']
        ops = re.findall(r"\[([^\]]+)\]", line)

        numbersFound = {0}

        # the screen starts with 0. The second part of the tuple is the depth (number of keystrokes)
        queue = deque([(0, 0)])

        # breadth first search
        while queue:
            # popleft uses this queue as a FIFO
            node, depth = queue.popleft()
            if node > 9999:
                continue

            for op in ops:
                nextNum = CalcValue(node, op)
                if nextNum not in numbersFound and nextNum <= 9999:
                    numbersFound.add(nextNum)
                    queue.append((nextNum, depth + 1))

    sortedOutput = sorted(numbersFound)
    print(sortedOutput)
    print(sum(sortedOutput))



if __name__ == "__main__":
    main()
