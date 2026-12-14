text = input("Введите текст: ")
letters = 0
digits = 0
punct = 0
spaces = 0
punct_marks = ".,!?:;"

for char in text:
    if char.isalpha():
        letters += 1
    elif char.isdigit():
        digits += 1
    elif char in punct_marks:
        punct += 1
    elif char.isspace():
        spaces += 1

print(f"букв = {letters}")
print(f"цифр = {digits}")
print(f"знаков препинания = {punct}")
print(f"пробелов = {spaces}")