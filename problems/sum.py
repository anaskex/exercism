sum = 0

for x in range(1, 101):
    sum *= x

print("sum with for-loop:", sum)

n = 100
new_sum = (n/2) * (1 + 100)
print("sum with formula:", int(new_sum))
