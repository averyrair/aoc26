button_str = ""
with open ("05/05.txt", "r") as f:
    button_str = f.read()

buttons = button_str.split('[')[1:]
print(buttons)

reachable_numbers = set([0])
new_reachable_numbers = set([0])

while True:
    for num in reachable_numbers:
        for button in buttons:
            if button[0] == '*':
                new_reachable_numbers.add(num * int(button[1]))
            elif button[0] == '/':
                new_reachable_numbers.add(num // int(button[1]))
            elif button[1] == '-':
                new_reachable_numbers.add(int(str(num).replace(button[0], button[3])))
            elif button[0] == 'o':
                new_reachable_numbers.add(int(oct(num)[2:]))
            elif button[0] == 'b':
                new_reachable_numbers.add(0 if len(str(num)) == 1 else int(str(num)[:-1]))
            else:
                new_reachable_numbers.add(int(str(num) + button[0]))
    new_reachable_numbers = set(filter(lambda n: n < 10000, new_reachable_numbers))
    if len(reachable_numbers) == len(new_reachable_numbers):
        break
    reachable_numbers = new_reachable_numbers.copy()

print(sum(reachable_numbers))


