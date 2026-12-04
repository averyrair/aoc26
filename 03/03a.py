grid = []
square_count = 0
with open("03/03.txt", "r") as f:
    line = f.readline()
    while line != "":
        grid.append(line)
        line = f.readline()

for row in range(len(grid)):
    for tree1 in range(len(grid[row])):
        if grid[row][tree1] != '#':
            continue
        for tree2 in range(tree1+1, len(grid[row])):
            if grid[row][tree2] != '#':
                continue
            square_size = tree2-tree1
            if row + square_size >= len(grid):
                continue
            if grid[row+square_size][tree1] != '#':
                continue
            if grid[row+square_size][tree2] != '#':
                continue
            square_count += 1

print(square_count)
    


