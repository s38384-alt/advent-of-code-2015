with open("input.txt") as f:
    text = f.read()

target = None
counter = 0

for i, sign in enumerate(text, start=1):
    if sign == "(":
        counter += 1
    elif sign == ")":
        counter -= 1

    if target is None and counter == -1:
        target = i

print(f"Part 1: {counter}")
print(f"Part 2: {target}")