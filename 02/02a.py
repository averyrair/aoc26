program = ""
with open("02/02.txt", "r") as f:
    program = f.read()

total_distance = 0
current_mod_position = 0
character_map = {'r': 0, 'o': 1, 'y': 2, 'g': 3, 'b': 4, 'v': 5}
for c in program:
    if character_map[c] > current_mod_position:
        total_distance += character_map[c] - current_mod_position
    else:
        total_distance += (6 - current_mod_position) + character_map[c]
    current_mod_position = character_map[c]

print(total_distance)