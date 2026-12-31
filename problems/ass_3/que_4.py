def sales_report(*args,**kwargs):
    total=sum(args)
    print("total spend ",total)
    print("number of information",len(kwargs))
    (print("entra information "))
    for key , value in kwargs.items():
        print(key.title() ," ",value)
sales_report(2000,3000,4000,5000,name="anuj",location="ranchi")