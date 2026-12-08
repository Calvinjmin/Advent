grid = []
TREE = '#'

def readInput():
	with open("input.txt", "r", encoding="utf-8") as file:
		content = file.read().splitlines() 
	
	global grid
	grid = content

def part1():
	readInput()
	rows = len(grid)
	cols = len(grid[0])

	ans = 0

	for i in range(rows):
		for j in range(cols):
			if grid[i][j] != TREE:
				continue

			for next_j in range(j + 1, cols):
				if grid[i][next_j] != TREE:
					continue

				side = next_j - j
				bottom_i = i + side
				if (
					bottom_i < rows
					and grid[bottom_i][next_j] == TREE
					and grid[bottom_i][j] == TREE
				): 
					ans += 1

	print( ans )	

def part2():
	readInput()
	rows = len(grid)
	cols = len(grid[0])

	ans = 0

	for i in range(rows):
		for j in range(cols):
			if grid[i][j] != TREE:
				continue

			## == Consolidate both the regular and rotated calculation == ##
			## Example: (0,1) (1,4) (3,0) (4,3) 
			for next_i in range(i, rows):
				# Find difference like above for Y
				dr = next_i - i
				# Subtract difference and make sure it's a valid point
				if j - dr < 0:
					break

				for next_j in range(j + 1, cols):
					if grid[next_i][next_j] != TREE:
						continue

					# Same logic as above but for new X
					dc = next_j - j
					if next_i + dc >= rows:
						break

					if (
						grid[next_i + dc][next_j - dr] == TREE
						and grid[i + dc][j - dr] == TREE
					): ans += 1

	print( ans )	

part1()
part2()
