import fileinput

numbers = [0] * 1000

input = fileinput.input("Input1.txt")
for num in input:
  numbers[int(num)] += 1

id = 1
for i in range(3):
    highest = 0
    index = 0
    for num in numbers:
         if num > highest:
            highest = num
            index = numbers.index(num)
    numbers[index] = 0
    id *= index
print("Highest: " + str(id))

id = 1
for i in range(3):
    lowest = 1000
    index = 0
    for num in numbers:
        if num == 0:
            continue
        if num < lowest:
            lowest = num
            index = numbers.index(num)
    numbers[index] = 1000
    id *= index
print("Lowest: " + str(id))