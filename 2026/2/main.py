program = []

idx_map = {
  'r' : 0,
  'o' : 1,
  'y' : 2,
  'g' : 3,
  'b' : 4,
  'v' : 5,
}

def readInput():
    with open("input.txt", "r", encoding="utf-8") as file:
      context = file.read().splitlines() 

    global program
    program = context[0]

def part1():
  readInput()
  curr = 0
  dist = 0
  for i in range(len(program)):
    # Next Target - Where we are now
    target = idx_map[program[i]]
    step = (target - curr) % 6
    
    # Full step
    if step == 0: step = 6

    # Increment
    dist += step
    curr = target

  print( dist)

def part2():
  # create a frequency map 
  freq_map = {
    'r' : 0,
    'o' : 0,
    'y' : 0,
    'g' : 0,
    'b' : 0,
    'v' : 0,
  }

  readInput()

  for value in program:
    freq_map[value] += 1
  
  curr = 0
  dist = 0
  availableOptions = len(program)
  first_move = True

  # Continue going through the freq map
  # Decide what is the next best step given the available options -> pop that option and continue
  while availableOptions > 0:
      best_step = 0
      best_color = None

      for color, count in freq_map.items():
          if count > 0:
              target = idx_map[color]
              step = (target - curr) % 6
              if step == 0:
                  step = 6
              
              if step > best_step:
                  best_step = step
                  best_color = color

      # Move to the best color and decrement its count
      dist += best_step
      curr = idx_map[best_color]
      freq_map[best_color] -= 1
      availableOptions -= 1

  print(dist)

# part1()
part2()