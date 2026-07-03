n = int(input("n= "))
sonlar = []

for i in range(1,n+1):
    son= int(input(f"{i}-son: "))
    sonlar.append(son)

print(*sonlar)
max=sonlar[0]
for i in range(1,len(sonlar)):
    if sonlar[i]>max:
        max=sonlar[i]
        
print(f"\nMax son: {max}")