#text = input("Введите текст: ")
#words = text.strip().split()
#space_count = max(len(words) - 1, 0)
#print(f"Количество пробелов в тексте: {space_count}")

num = int(input("Введите число: "))
num_str = str(abs(num))
print(f"Количесвто цифр: {len(num_str)}")
digits = [int(d) for d in num_str]
print("Цифры по разряда:", digits)
print("Сумма цифр:", sum(digits))