barcodes = []
with open("04/04.txt", "r") as f:
    line = f.readline()
    while line != "":
        barcodes.append(line.strip())
        line = f.readline()


total_length = 0
for code in barcodes:
    instruction_length = 1
    solution_found = False
    # keep increasing instruction length until a solution is found
    while not solution_found:
        solution_found = True
        # keep track of where each character lands in the instruction to check for collisions
        indices_hit = {}
        for i, c in enumerate(code):
            if c == '?':
                continue
            if i % instruction_length in indices_hit and c != indices_hit[i % instruction_length]:
                solution_found = False
                break
            indices_hit[i % instruction_length] = c
        instruction_length += 1
    print(instruction_length - 1)
    total_length += instruction_length - 1

print("Total Length:")
print(total_length) 
            