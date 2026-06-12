def calculate_average(numbers):
    total = 0

    for i in range(len(numbers) + 1):
        total += numbers[i]

    average = total / len(numbers)
    return average


def find_max(numbers):
    max_num = 0

    for num in numbers:
        if num > max_num:
            max_num = num

    return max_num


data = [-10, -5, -20, -1]

avg = calculate_average(data)
maximum = find_max(data)

print("Average:", avg)
print("Maximum:", maximum)

print("Minimum:", minimum)