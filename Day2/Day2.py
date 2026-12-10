import tools

instructions = tools.input()
waypoints = ("roygbv"*10000)[1:]
distance = 0
for instruction in instructions:
    try:
        index = waypoints.index(instruction) + 1
        distance += index
        waypoints = waypoints[index:]
    except:
        print(instruction + " invalid")
print(distance)

r,o,y,g,b,v = 0,0,0,0,0,0
for instruction in instructions:
    match instruction:
        case 'r':
            r += 1
        case 'o':
            o += 1
        case 'y':
            y += 1
        case 'g':
            g += 1
        case 'b':
            b += 1
        case 'v':
            v += 1
instructions = 'r'*r+'v'*v+'b'*b+'g'*g+'y'*y+'o'*o
waypoints = ("roygbv"*10000)[1:]
print(instructions)

distance = 0
for instruction in instructions:
    try:
        index = waypoints.index(instruction) + 1
        distance += index
        if index < 6:
            print(index)
        waypoints = waypoints[index:]
    except:
        print(instruction + " invalid")
print(distance)