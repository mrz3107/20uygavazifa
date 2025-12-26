for i in range(1, 11):
    print(i)

i = 0
while i < 5:
    print("Salom")
    i += 1

n = int(input("Son kiriting: "))
while n >= 1:
    print(n)
    n -= 1

for i in range(2, 21, 2):
    print(i)

for i in range(1, 20, 2):
    print(i)

ism = input("Ismingizni kiriting: ")
for i in range(10):
    print(ism)

n = int(input("Son kiriting: "))
yigindi = 0
for i in range(1, n + 1):
    yigindi += i
print("Yig‘indi:", yigindi)

n = int(input("Son kiriting: "))
faktorial = 1
for i in range(1, n + 1):
    faktorial *= i
print("Faktorial:", faktorial)

yigindi = 0
for i in range(1, 101):
    yigindi += i
print("Yig‘indi:", yigindi)

for i in range(1, 51):
    print(i, "kvadrati =", i * i)

matn = input("Matn kiriting: ")
for belgi in matn:
    print(belgi)

for i in range(1, 101):
    if i % 3 == 0 and i % 5 == 0:
        print(i)

n = input("Son kiriting: ")
yigindi = 0
for raqam in n:
    yigindi += int(raqam)
print("Raqamlar yig‘indisi:", yigindi)

yigindi = 0
while True:
    n = int(input("Son kiriting: "))
    if n == 0:
        break
    yigindi += n
print("Yig‘indi:", yigindi)

for i in range(1, 21):
    if i % 2 != 0:
        print(i, "kvadrati =", i * i)

n = input("Son kiriting: ")
print("Teskari:", n[::-1])

n = int(input("Son kiriting: "))
for i in range(1, n + 1):
    if n % i == 0:
        print(i)

matn = input("Matn kiriting: ")
unlilar = "aeiouAEIOU"
soni = 0

for harf in matn:
    if harf in unlilar:
        soni += 1

print("Unli harflar soni:", soni)

n = int(input("Son kiriting: "))

for son in range(2, n + 1):
    tub = True
    for i in range(2, son):
        if son % i == 0:
            tub = False
            break
    if tub:
        print(son)

import random

kompyuter = random.randint(1, 100)

togri_son = 11

while True:
    taxmin = int(input("Son kiriting: "))
    if taxmin < togri_son:
        print("Kattaroq son kiriting")
    elif taxmin > togri_son:
        print("Kichikroq son kiriting")
    else:
        print("To‘g‘ri topdingiz!")
        break
