totalItems = int(input())
items = {}

for i in range(totalItems):
    data = input().split()
    nameItem = data[0]
    stockItem = int(data[1])
    items[nameItem] = stockItem

searchItem = input()

for name, stock in items.items():
    print(f"{name} : {stock}")

if searchItem in items:
    print(f"Stok {searchItem} saat ini : {items[searchItem]}")
else:
    print(f"Barang {searchItem} tidak ada di gudang")