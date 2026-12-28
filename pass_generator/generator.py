def calculate_average(numbers):
    if not numbers:
        return 0

    total = sum(numbers)
    return total / len(numbers)


scores = [18, 15, 20, 17, 19]

average = calculate_average(scores)

print(f"Average score: {average}")