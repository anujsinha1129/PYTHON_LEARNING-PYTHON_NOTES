import time 
import random
def timer(f):
    def wrapper():
        start=time.time()
        f()
        end=time.time()
        print("total exicution time is ",end-start)
    return wrapper()
@timer
def r():
    dur=random.uniform(0.5,1.5)
    print("sleep duration is",dur,"sec")
    time.sleep(dur)

    
