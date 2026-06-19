def rombus():
    n=int(input("enter number of rows"))
    j=n-1
    for i in range(n):
        print("  "*j,"* "*n)
        j-=1
    ##while loop
    print("while loop")
    n=int(input("enter number of rows"))
    j=n-1
    k=1
    while(k<n):
        print("  "*j,"* "*n)
        j-=1
        k+=1
rombus()        

