barcode = ""
with open("04/04.txt", "r") as f:
    barcode = f.read().replace("\n", "")

instruction_length = 1
solution_found = False
# keep increasing instruction length until a solution is found
while not solution_found:
    solution_found = True
    # keep track of where each character lands in the instruction to check for collisions
    indices_hit = {}
    for i, c in enumerate(barcode):
        if c == '?':
            continue
        if i % instruction_length in indices_hit and c != indices_hit[i % instruction_length]:
            solution_found = False
            break
        indices_hit[i % instruction_length] = c
    instruction_length += 1
print(instruction_length - 1)

            