
file = open("second/input.txt")
ranges = list(map(lambda x: x.strip(), file.readlines()))
file.close()

def hasPattern(s: str) -> bool:
    return len(s) > 1 and s in (s + s)[1:-1]

def solveTask():
    addedIdsValue = 0

    for r in ranges:
        firstIdRange = int(r.split("-")[0].rstrip(","))
        lastIdRange = int(r.split("-")[1].rstrip(","))

        for idVal in range(firstIdRange, lastIdRange + 1):
            strId = str(idVal)

            if hasPattern(strId):
                addedIdsValue += idVal

    print("Added ID:", addedIdsValue)


solveTask()

