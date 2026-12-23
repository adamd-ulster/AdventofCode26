roygbv = ["r","o","y","g","b","v"]

def calculate_distance(color_list, filepath):
    color_positions = {color: position for position, color in enumerate(color_list)}
    current_position = 0
    total_distance = 0
    with open(filepath, "r") as file:
        for char in file.read().strip():
            target_position = color_positions[char]
            distance = ((target_position - current_position) % len(color_list)) or len(color_list)
            total_distance += distance
            current_position = target_position
    print(f"total_distance: {total_distance}")

def main():
    calculate_distance(roygbv, r"/Users/adam/Documents/Advent of Code 26/input2.txt")

if __name__ == '__main__':
    main()