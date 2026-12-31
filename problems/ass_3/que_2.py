while True:
    command=input("enter the operation add/sub/multi/divide/ and to end write  exit ")
    if command=="exit":
        print("program terminated ")
        break
    ope=command.split()
    if len(ope)!=3:
        print("invalid input yry again")
        continue
    operation=ope[0]
    first=float(ope[1])
    second=float(ope[2])
    if operation=="add":
        print(f"{first} + {second} = {first+second} ")
    elif(operation=="sub"):
        print("result",first-second)
    elif operation=="multi":
        print("result",first+second)
    elif(operation=="divide"):
        if second==0:
            print("invalid input")
        else:
            print("result is ",first/second)
    else:
        print("invalid operation ")