import itertools
import random 

iteratorA = iter(itertools.cycle(range(0,2)))

for i in range(10):
    print(next(iteratorA))

directions = ["N", "E", "S", "W"]
iteratorB = iter(lambda: random.choice(directions), -1)

for i in range(10):
    print(next(iteratorB))

iteratorC = iter(itertools.cycle(range(0, 7)))

for i in range(10):
    print(next(iteratorC))