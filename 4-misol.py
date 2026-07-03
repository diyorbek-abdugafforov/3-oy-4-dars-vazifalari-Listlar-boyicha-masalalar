n = int(input("n= "))
sonlar = []

for i in range(1,n+1):
    son= int(input(f"{i}-son: "))
    sonlar.append(son)

print(*sonlar)
min=sonlar[0]
for i in range(1,len(sonlar)):
    if sonlar[i]<min:
        min=sonlar[i]
print(f"\nMin son: {min}")