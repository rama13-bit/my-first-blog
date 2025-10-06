n = int(input("Введите сколько элемента будет в списке: "))
sp = []
for i in range (n):
    num = int(input(f"Введи число {i+1}:"))
    sp.append(num)
print(sp)
s = sum(sp)
print("Сумма чисел =", s)
a = sum(num) / len(num)
print(a)
