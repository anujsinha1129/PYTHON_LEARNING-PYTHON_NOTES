lst=tuple(map(int,input("enter the integers seperated by spaces ").split()))
first_number,second_number,*remaining_number=lst
print("first_number",first_number)
print("second_number",second_number)
print("remaining_number",remaining_number)
first_number,second_number=second_number,first_number
print("after swapping: first:",first_number," second:",second_number)
print("sum of remaining",sum(remaining_number))
print("unpacking example ")
first,*middle_number,last=lst
print("first:",first)
print("middle:",middle_number)
print("last:",last)