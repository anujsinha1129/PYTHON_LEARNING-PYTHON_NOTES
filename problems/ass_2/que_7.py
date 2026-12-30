lst = [4, 2, 7, 4, 2, 4, 9, 7, 9, 9]
n= {n for n in lst}

print("Unique numbers:", n)
frequency = {x: lst.count(x) for x in n}
print("Frequency dictionary:", frequency)
sort= sorted(n,key=lambda n: frequency[n],reverse=True) # sorted ka syntex [sorted(iterable, key=None, reverse=False)]
print("Sorted by frequency:", sort)
