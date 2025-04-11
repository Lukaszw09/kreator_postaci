import random

min = 0
numbers = []
for i in range(20):
    numbers[i] = random.randint(1, 100)

for i in len(numbers):
    for j in len(numbers):
        if i < j:
            if numbers[i] - j > min:
                min = numbers[i] - j
                m = i
                n = i


print(numbers[m],m,n)