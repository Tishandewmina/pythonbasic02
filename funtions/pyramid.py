def pyramid():
    n=int(input("enter number of rows"))
    j=n-1
    k=1
    for i in range(1,n+1):
        print(" "*j,"*"*k)
    
        k+=2
        j-=1
pyramid()        