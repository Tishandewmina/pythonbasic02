def sqare():
    n=int(input("enter number of rows"))
    j=n-1
    for i in range(1,n+1):
        print("  "*j,"* "*i)
        j-=1
    ##while loop
    print("while loop")
    n=int(input("enter number of rows"))
    j=n-1
    k=1
    while(k<=n):
        print("  "*j,"* "*k)
        j-=1
        k+=1
sqare()        
