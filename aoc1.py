numbers_dict = {}
with open(r"/Users/adam/Documents/Advent of Code 26/input1.txt", "r") as file:
   for line in file:
       num = int(line.strip())
       numbers_dict[num] = numbers_dict.get(num, 0) + 1

top_three = sorted(numbers_dict, key=numbers_dict.get, reverse=False)[:3]
multiply = top_three[0] * top_three[1] * top_three[2]
print(multiply)