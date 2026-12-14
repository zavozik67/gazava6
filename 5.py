count = int(input("Сколько чисел вы хотите ввести? "))
numbers = []

for i in range(1, count + 1):
    num = float(input(f"Введите число {i}: "))
    numbers.append(num)

max_num = max(numbers)
min_num = min(numbers)
avg = sum(numbers) / count

above_avg = 0
for num in numbers:
    if num > avg:
        above_avg += 1

print("Результаты:")
print(f"Максимальное: {max_num:g}")
print(f"Минимальное: {min_num:g}")
print(f"Среднее: {avg}")
print(f"Чисел больше среднего: {above_avg}")