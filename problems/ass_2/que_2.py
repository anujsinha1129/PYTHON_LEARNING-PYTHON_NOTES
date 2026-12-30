n=int(input("Enter the number of integer u want to enter : "))
integers=[]
for i in range(n):
    a=int (input("Enter the integer : "))
    integers.append(a)
print("You entered:", integers)
dic={"Prime Numbers":[],"Composite Numbers":[],"Perfect Squares":[],"Perfect Cubes":[]}
def classi(integers):
    for i in integers:
        prime(i)
        composite(i)
        perfect_square(i)
        perfect_cube(i)
      
def prime(n):
    if n <= 1:
        return

    for i in range(2, n):
        if n % i == 0:
            break
    else:
        dic["Prime Numbers"].append(n)
def composite(n):
    if n <= 1:
        return
    count = 0
    for i in range(2, n):
        if n % i == 0:
            count += 1
    if count >=1:
        dic["Composite Numbers"].append(n)
def perfect_square(n):
    if n < 0:
        return
    root = int(n**0.5)
    if root * root == n :
        dic["Perfect Squares"].append(n)
def perfect_cube(n):
    if n < 0:
        return
    root = int(n**(1/3))
    if root * root * root == n :
        dic["Perfect Cubes"].append(n)
classi(integers)

print (dic)