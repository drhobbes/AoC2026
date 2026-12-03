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

def is_skew_square(top_row,top_col,left_row,left_col):
  row_dist = left_row - top_row
  col_dist = top_col - left_col

  # add col_dist to top_row and row_dist to top_col to check for right corner
  new_row = top_row+col_dist
  new_col = top_col+row_dist
  if new_row >= len(layout) or new_col >= len(layout[new_row]) or layout[new_row][new_col] != '#':
    return False

  # add col_dist to left_row and row_dist to left_col to check for bottom corner
  new_row = left_row+col_dist
  new_col = left_col+row_dist
  if new_row >= len(layout) or new_col >= len(layout[new_row]) or layout[new_row][new_col] != '#':
    return False

  return True

# rotated squares
for i in range(len(layout)-2):
  for j in range(len(layout[i])-1):
    if layout[i][j] == '#':
      # potential top corner
      for k in range(i+1,len(layout)-1):
        for l in range(j):
          if layout[k][l] == '#':
            # potential left corner
            if is_skew_square(i,j,k,l):
              total_squares += 1

print('part2:',total_squares)
