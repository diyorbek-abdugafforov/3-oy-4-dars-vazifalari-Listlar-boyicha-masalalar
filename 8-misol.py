sonlar = [1,2,3,4,5,6,7,8,9,10]
print(*sonlar)

n = int(input("n= "))


for i in range(1,n+1):
    son= int(input(f"{i}-son: "))
    sonlar.extend(str(son))


print("Qo'shilgan holati: ")
for son in sonlar:
    print(son, end=" ")
