def odd():
    n=int(input("enter the number  "))
    for i in range(1,n+1):
        if(i%2==1):
            print(i)
        else:
            pass        
    ##while loop
    print("while loop")
    n=int(input("enter the number  ")) 
    j=1
    while(j<=n):
        if(j%2==1):
            print(j)
            j+=1
        else:
            j+=1
            pass
odd()              