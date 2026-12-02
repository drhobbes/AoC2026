pattern = list('roygbv')

with open('day02_input.txt', 'r') as f:
  program = list(f.readline().strip())

start = 'r'

def dist(curr_stn, next_stn):
  curr_ind = pattern.index(curr_stn)
  next_ind = pattern.index(next_stn)
  return next_ind-curr_ind if next_ind > curr_ind else next_ind-curr_ind+len(pattern)

total = 0
counts = {}
for stn in program:
  total += dist(start, stn)
  start = stn
  if stn not in counts:
    counts[stn] = 1
  else:
    counts[stn] += 1
print('part1:',total)

print(counts)

optimal = 'rvbgyo'

part2_total = 0
prev = 'r'
for i in range(len(optimal)):
  if optimal[i] in counts:
    part2_total += (counts[optimal[i]]-1)*6 + dist(prev, optimal[i])
    prev = optimal[i]

print('part2:',part2_total)
