n = int(input("n= "))
sonlar = []

for i in range(1,n+1):
    son= int(input(f"{i}-son: "))
    sonlar.append(son)

print(*sonlar)
print("Juft sonlar: ")
for son in sonlar:
    if son%2==0:
        print(son,end=" ")