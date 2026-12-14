# import time
# def timer(func, *args):
#     start = time.clock()
#     for i in range(1000):
#         func(*args)
#     return time.clock() - start   #устаревше с 3.8


import time
def timer(func, *args):
    start = time.perf_counter()
    for i in range(1000):
        func(*args)
    return time.perf_counter() - start   
    
# print(timer(lambda x: x + x, 100))