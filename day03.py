layout = []
with open('day03_input.txt','r') as f:
  for line in f:
    layout.append(line.strip())

total_squares = 0
for i in range(len(layout)-1):
  for j in range(len(layout[i])-1):
    if layout[i][j] == '#':
      # potential upper left corner
      for k in range(j+1, len(layout[i])):
        if layout[i][k] == '#':
          # potential upper right corner
          d = k-j
          if i+d < len(layout):
            total_squares += 1 if layout[i+d][j] == '#' and layout[i+d][k] == '#' else 0

print('part1:', total_squares)

# TODO: rotated squares
