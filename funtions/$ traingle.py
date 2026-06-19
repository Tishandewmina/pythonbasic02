def traingle(): 
    n=int(input("enter number of rows"))
    j=n-1
    k=1
    for i in range(1,n+1):
        if(i%2==1):
            print(j*" ","*"*k)
            k+=2
            j-=1
        else:
            print(j*" ","$"*k)
            k+=2
            j-=1
traingle()         

