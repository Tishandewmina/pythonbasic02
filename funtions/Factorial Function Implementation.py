def factoria():
    n=int(input("enter the number"))
    fac=1
    if(n==0):
        print(1)
    else:
        for i in range(1,n+1):
            fac=fac*i    
    print(fac)        
    ##while loop
    print("while loop")
    n=int(input("enter the number"))
    fac=1
    j=1
    if(n==0):
        print(1)
    else:
        while(j<=n):
            fac=fac*j 
            j+=1
    print(fac)
factoria()           