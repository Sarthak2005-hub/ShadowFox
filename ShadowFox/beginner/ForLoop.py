import random

count6 = 0
count1 = 0

for i in range(20):
    num = random.randint(1,6)
    print(num)

    if num == 6:
        count6 += 1
    if num == 1:
        count1 += 1

print("6 came:", count6, "times")
print("1 came:", count1, "times")