totalItems = int(input())
items = {}

for i in range(totalItems):
    data = input().split()
    nameItem = data[0]
    stockItem = int(data[1])
    items[nameItem] = stockItem

totalSales = int(input())

for i in range(totalSales):
    data = input().split()
    nameItem = data[0]
    soldItem = int(data[1])

    if nameItem in items:
        if soldItem <= items[nameItem]:
            items[nameItem] -= soldItem
            print(f"Terjual {nameItem} {soldItem}, sisa {items[nameItem]}")
        else:
            print(f"Stok {nameItem} tidak cukup")
    else:
        print(f"Barang {nameItem} tidak ada di gudang")

print(f"Stok akhir : {items}")