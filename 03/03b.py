trees = set()
square_count = 0
with open("03/03.txt", "r") as f:
    line_index = 0
    line = f.readline()
    while line != "":
        for i in range(len(line)):
            if line[i] == '#':
                trees.add((i, line_index))
        line = f.readline()
        line_index += 1


tree_list = list(trees)
for tree1 in range(len(tree_list)):
    for tree2 in range(tree1+1, len(tree_list)):
        x_dif = tree_list[tree2][0] - tree_list[tree1][0]
        y_dif = tree_list[tree2][1] - tree_list[tree1][1]

        # option 1
        if (tree_list[tree1][0] + y_dif, tree_list[tree1][1] - x_dif) in tree_list and (tree_list[tree2][0] + y_dif, tree_list[tree2][1] - x_dif) in tree_list:
            square_count += 1
        # option 2
        if (tree_list[tree1][0] - y_dif, tree_list[tree1][1] + x_dif) in tree_list and (tree_list[tree2][0] - y_dif, tree_list[tree2][1] + x_dif) in tree_list:
            square_count += 1

print(square_count // 4)

    


