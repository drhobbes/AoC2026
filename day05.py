with open('day05_input.txt','r') as f:
  button_list = f.readline().strip()

buttons = []
while '[' in button_list:
  start_ind = button_list.index('[')
  end_ind = button_list.index(']')
  buttons.append(button_list[start_ind+1:end_ind])
  button_list = button_list[end_ind+1:]

print(buttons)

def push(button, display):
  if button[0] == '*':
    return display * int(button[1:])
  if button[0] == '/':
    return display // int(button[1:])
  if button == 'oct':
    return int(oct(display)[2:])
  if button == 'bksp':
    return int(str(display)[:-1]) if display > 9 else 0
  if '->' in button:
    arrow_ind = button.index('->')
    display_str = str(display)
    return int(display_str.replace(button[:arrow_ind],button[arrow_ind+2:]))
  else:
    return int(str(display)+button) if display != 0 else int(button)

first_results = []
for button in buttons:
  num = push(button, 0) # first press
  if num not in first_results:
    first_results.append(num)

second_results = []
for button in buttons:
  for result in first_results:
    num = push(button, result) # second press
    if num not in second_results:
      second_results.append(num)

third_results = []
for button in buttons:
  for result in second_results:
    num = push(button, result) # third press
    if num not in third_results:
      third_results.append(num)

for result in second_results:
  if result not in third_results:
    third_results.append(result)
for result in first_results:
  if result not in third_results:
    third_results.append(result)

print(third_results)
print('part1:', sum(third_results))

all_results = []
prev_results = [0]
results = []
new_value = True
press_count = 1
while new_value:
  print('  press',press_count)
  for button in buttons:
    for result in prev_results:
      num = push(button, result)
      if num < 10000 and num not in results:
        results.append(num)
  new_value = False
  for result in results:
    if result not in all_results:
      all_results.append(result)
      new_value = True
  if new_value:
    press_count += 1
  prev_results = results
  results = []

print('part2:', sum(all_results))
