from collections import Counter
import math

with open("day1.txt", "r") as f:
    ids = [int(x) for x in f.read().splitlines()]
freq = Counter(ids)
top_three = freq.most_common(3)   # part b: to get least three use freq.most_common()[-3:]

three_nos = [item[0] for item in top_three]
answer = math.prod(three_nos)
print(answer)
