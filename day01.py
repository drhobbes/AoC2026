counts = {}
with open('day01_input.txt','r') as f:
  for line in f:
    if line.strip() not in counts:
      counts[line.strip()] = 1
    else:
      counts[line.strip()] += 1

def find_max(counts, exclude):
  curr_max_count = 0
  curr_max = ''
  for val in counts:
    if val not in exclude:
      if counts[val] >= curr_max_count:
        curr_max_count = counts[val]
        curr_max = val
  return curr_max

top3 = []
for i in range(3):
  top3.append(find_max(counts, top3))

part1 = 1
for val in top3:
  part1 *= int(val)
print('part1:', part1)

def find_min(counts, exclude, max_count):
  curr_min_count = max_count
  curr_min = ''
  for val in counts:
    if val not in exclude:
      if counts[val] <= curr_min_count:
        curr_min_count = counts[val]
        curr_min = val
  return curr_min

bottom3 = []
for i in range(3):
  bottom3.append(find_min(counts, bottom3, counts[top3[0]]))

part2 = 1
for val in bottom3:
  part2 *= int(val)
print('part2:', part2)
