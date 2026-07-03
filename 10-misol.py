sonlar = [1,2,3,4,5,6,7,8,9,10]
print(*sonlar)

n = int(input("Son kiriting: "))

count=0

for i in range(1,len(sonlar)-1):
    if sonlar[i]==n:
        count+=1

if count==0:
    print("Mavjud emas!!!")
else:
    print(f"Mavjud!!!   {count} marta uchragan")

