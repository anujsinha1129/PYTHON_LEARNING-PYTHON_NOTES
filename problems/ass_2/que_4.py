matrix=[[],[]]
for i in range(2):
    for j in range(2):
        if i==0:
            a=int(input("Enter the element in row 1 matrix : "))
        else:
            a=int(input("Enter the element in row 2 matrix : "))
        matrix[i].append(a)
matrix1=[[],[]]
for i in range(2):
    for j in range(2):
        if i==0:
            a=int(input("Enter the element in row 1 matrix : "))
        else:
            a=int(input("Enter the element in row 2 matrix : "))
        matrix1[i].append(a)
sum1=[[],[]]
for i in range(2):
    for j in range(2):
        sum1[i].append(matrix[i][j]+matrix1[i][j])
print("Sum of two matrices is:")
for ele in sum1:
    print(ele)

product=[[],[]]
for i in range(2):
    for j in range(2):
        product[i].append(matrix[i][j]*matrix1[i][j])
print("Product of two matrices is:")
for ele in product:
    print(ele)
print("First matrix is:")
for ele in matrix:
    print(ele)
print("Second matrix is:")
for ele in matrix1:
    print(ele)

product.sort(key=lambda x: sum(x))
print("Sorted product matrix is:")
for ele in product:
    print(ele)