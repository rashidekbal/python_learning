import time
def checkPerformance(func):
    def wrapper(*args,**kwargs):
        start=time.time()
        func(*args,**kwargs)
        end=time.time()
        print(f"total time taken {end-start}")
    return wrapper

@checkPerformance
def countBillion():
    i=0
    while i<9999999:
        i+=2
countBillion()

