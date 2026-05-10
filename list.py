lst=['apple','Gava','Mango','Banana','Kiwi']
print("Length of list:",len(lst))
print("First Element:",lst[0])
print("Last Element:",lst[-1])

lst.append('papaya')
print("Updated List:",lst)

lst.remove('Gava')
print("Updated List:",lst)

lst.sort()
print("Sorted List:",lst)
lst.pop(1)
print("Updated List:",lst)
lst.reverse()
print("Reserved List:", lst)
print("Mutiplication on List:", lst)
lst= lst[:4]
print("Sliced List:", lst)
lst.clear()
print("Updated List:", lst)