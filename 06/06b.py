connections = {}
with open("06/06.txt", "r") as f:
    line = f.readline()
    while line != "":
        index = line[:line.find('-')]
        connected_to = line[line.find('-') + 1:].replace('\n', '').split(',')
        if index not in connections:
            connections[index] = set()
        for c in connected_to:
            connections[index].add(c)
            if c not in connections:
                connections[c] = set()
            connections[c].add(index)
        line = f.readline()

# find the corners
corners = set()
for light, cons in connections.items():
    if len(cons) == 2:
        corners.add(light)

# find the corner that is at distance 77 from light 1. That will lock in the top left corner
# 




