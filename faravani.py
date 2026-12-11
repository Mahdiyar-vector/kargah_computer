i = [1, 6, 5, 3, "car", "bicycle",
     "home", 3, "computer", 3.5, 3.5, "car", 6, "home"]

frequency = {}

for item in i:
    if item in frequency:
        frequency[item] += 1
    else:
        frequency[item] = 1

print(frequency)
