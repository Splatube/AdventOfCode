import tools

map = tools.inputList()
patterns = 0
for square in map:
    if square == "#":
        index = map.index("#")
        temp = index+1
        while temp > 141:
            temp -= 141
        for n in range(1,141-temp+1):
            if not((index+n)>len(map)-1 or (index+(141*n))>len(map)-1 or (index+(141*n)+n)>len(map)-1):
                if map[index+n] == "#" and map[index+(141*n)] == "#" and map[index+(141*n)+n] == "#" :
                    patterns += 1
        map[index] = "."
print(patterns)