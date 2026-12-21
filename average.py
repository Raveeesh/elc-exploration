def average(marks):
    total = 0
    for i in range(len(marks)):
        total += marks[i]
    return total / len(marks)

print(average([80, 90, 70]))
