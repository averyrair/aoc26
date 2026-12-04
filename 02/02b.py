program = ""
with open("02/02.txt", "r") as f:
    program = f.read()

red = program.count('r')
orange = program.count('o')
yellow = program.count('y')
green = program.count('g')
blue = program.count('b')
violet = program.count('v')

print(6 * red + 5 + 6 * (orange - 1) + 5 + 6 * (yellow - 1) + 5 + 6 * (green - 1) + 5 + 6 * (blue - 1) + 5 + 6 * (violet - 1))