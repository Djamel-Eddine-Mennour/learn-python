total = 0
even_total = 0

for i in range(1, 101):
    total += i
    print(i)

    if i % 2 == 0:
        even_total += i

print("Sum:", total)
print("Even sum:", even_total)