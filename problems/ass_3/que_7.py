import random
def sensordatastream():
    for i in range(10):
        temp=random.randint(20,30)
        yield temp
for temp in sensordatastream():
    print(temp,"・")