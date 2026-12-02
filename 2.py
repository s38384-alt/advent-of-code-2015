with open("input.txt") as f:
    dimensions = [line.strip() for line in f if line.strip()]

total_paper_measure = 0
total_ribbon_length = 0

for line in dimensions:
    l, w, h = sorted(int(i) for i in line.split("x"))

    total_paper_measure += 2*l*w + 2*w*h + 2*l*h + l*w
    total_ribbon_length += 2*l + 2*w + l*w*h

print(f"Part 1: {total_paper_measure}")
print(f"Part 2: {total_ribbon_length}")