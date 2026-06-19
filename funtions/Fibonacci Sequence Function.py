def fibonacci():
    n=int(input("enter the number  "))
    f0=0
    f1=1
    if(n==0):
        print(0)
    elif(n==1):
        print(1)
    else:
        for i in range(2,n+1):
            fib=f1+f0
            f0=f1
            f1=fib
    print(fib)
    ##while loop
    i=2
    print("while loop")
    n=int(input("enter the number  "))
    f0=0
    f1=1
    if(n==0):
        print(0)
    elif(n==1):
        print(1)
    else:
        while(i<=n):
            fib=f1+f0
            f0=f1
            f1=fib
            i+=1
            
    print(fib)
fibonacci()            



