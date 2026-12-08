with open("input") as f:
    numbers = [int(line) for line in f]

frequency = {}
for number in numbers:
    if number in frequency:
        frequency[number] = frequency[number] + 1
    else:
        frequency[number] = 1

most_frequent = sorted(frequency, key=frequency.get, reverse=True)[:3]


total = 1
for one_most_frequent in most_frequent:
    total = one_most_frequent * total

print(total)
