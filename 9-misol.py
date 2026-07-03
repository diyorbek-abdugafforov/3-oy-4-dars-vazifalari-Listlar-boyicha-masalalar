sonlar = [1,2,3,4,5,6,7,8,9,10]
print(*sonlar)

n = int(input("Son kiriting: "))

print("O'chirilgan holati: ")
for i in range(1,len(sonlar)-1):
    if sonlar[i]==n:
        del sonlar[i]
print(*sonlar)
