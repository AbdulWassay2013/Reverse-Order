num = int(input("Enter a number: "))

temp = num
if temp < 0:
    temp = -temp

count = 0
while temp > 0:
    digit = temp % 10
    count = count + 1
    temp = temp // 10

if num == 0:
    count = 1

print(num, "has", count, "digits")
