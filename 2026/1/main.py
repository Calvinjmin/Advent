## Advent Day 1 - 2026 Part 1
from collections import defaultdict
import heapq


def part1():
  # Take top 3 elements (using heap to pop based on frequency)
  freq_map = defaultdict(int)

  # Read in File
  with open("input.txt", "r", encoding="utf-8") as file:
      context = file.read().splitlines() 

  # Sort based on Freq
  for value in context:
    freq_map[int(value)] += 1

  # Min Heap and Pop based on Value
  pq = []
  top_k = 3
  for value, freq in freq_map.items():
    heapq.heappush( pq, (freq, value))
    if len(pq) > top_k:
      heapq.heappop( pq )

  ans = pq[0][1] * pq[1][1] * pq[2][1]
  print( "Part 1:" , ans )

def part2():
  # Take top 3 elements (using heap to pop based on frequency)
  freq_map = defaultdict(int)

  # Read in File
  with open("input.txt", "r", encoding="utf-8") as file:
      context = file.read().splitlines() 

  # Sort based on Freq
  for value in context:
    freq_map[int(value)] += 1

  # Max Heap and Pop based on Value
  pq = []
  top_k = 3
  for value, freq in freq_map.items():
    heapq.heappush( pq, (-freq, value))
    if len(pq) > top_k:
      heapq.heappop( pq )

  ans = pq[0][1] * pq[1][1] * pq[2][1]
  print( "Part 2:",  ans )

## ==== Main Functions Calls === #
part1()
part2()