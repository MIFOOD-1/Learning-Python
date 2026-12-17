def countdown(n):
    if(n <= 0):
        print('stop')
        return 0
    print(n, end=' ')
    countdown(n-1)
    
countdown(5)