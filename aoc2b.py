from aoc2 import calculate_distance, roygbv

priority = ["r","v","b","g","y","o"]
temp_list = []

original_file = r"/Users/adam/Documents/Advent of Code 26/input2.txt"
with open(original_file, "r") as file:
    for char in file.read().strip():
        temp_list.append(char)
temp_list_sorted = sorted(temp_list, key=priority.index)

sorted_file = r"/Users/adam/Documents/Advent of Code 26/input2b.txt"
with open(sorted_file, "w") as file:
    for c in temp_list_sorted:
        file.write(c)

def main():
    calculate_distance(roygbv, sorted_file)

if __name__ == '__main__':
    main()