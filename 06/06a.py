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

# find the light furthest from all corners
active_lights = corners
new_active_lights = set()
unreached_lights = set(connections.keys()) - active_lights

while len(unreached_lights) > 1:
    for light in active_lights:
        for con in connections[light]:
            if con in unreached_lights:
                unreached_lights.remove(con)
                new_active_lights.add(con)
    active_lights = new_active_lights.copy()
    new_active_lights = set()

print(unreached_lights)



