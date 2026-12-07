instructions = open("input.txt").read()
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

