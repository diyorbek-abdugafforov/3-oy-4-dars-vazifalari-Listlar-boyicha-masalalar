n = int(input("n= "))
sonlar = []

for i in range(1,n+1):
    son= int(input(f"{i}-son: "))
    sonlar.append(son)

print(*sonlar)
print("Teskari holati: ")
for son in sonlar[::-1]:
    print(son, end=" ")