file = open("second/input.txt")
ranges = list(map(lambda x: x.strip(), file.readlines()))
file.close()

addedIdsValue = 0
for r in ranges:

    firstIdRange = int(r.split("-")[0].rstrip(","))
    lastIdRange = int(r.split("-")[1].rstrip(","))

    for id in range(firstIdRange, lastIdRange + 1):
        strId = str(id)
        half = len(strId) // 2          
        erste_haelfte = strId[:half]
        zweite_haelfte = strId[half:]

        if(erste_haelfte == zweite_haelfte):
            addedIdsValue = addedIdsValue + id

print("Added ID:", addedIdsValue)