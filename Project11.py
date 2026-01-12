item=["apple","banana","cherry","blueberry","kiwi","mango"]
print("lenght of list:", len(item))
print("first element:", item[0])
print("last element:", item[-1])

item.append("orange")
print("updates list:", item)

item.remove("kiwi")
print("updates list:", item)

item.sort()
print("sorted list:", item)

item.pop(3)
print("updates list:", item)

item.reverse()
print("reversed list:", item)

print("multiplication on list:", item*2)

item=item[:4]
print("sliced list:", item)

item.clear()
print("updates list:", item)