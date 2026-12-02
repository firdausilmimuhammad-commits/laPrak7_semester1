shopList = input().split(", ")
newItem = input()
shopList.append(newItem)

doneBuy = input().split(", ")

for i in doneBuy:
    if i in shopList:
        shopList.remove(i)
    else:
        print(f"{i} tidak ada di daftar")

print("Daftar belanja : ", shopList)
print("Jumlah barang : ", len(shopList))