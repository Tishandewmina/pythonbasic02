def rectangle():
    n=int(input("enter the number of rows"))
    for i in range(1,n+1):
        print("* "*i)
    ##while loop
    print("while loop")
    n=int(input("enter the number of rows"))
    i=1
    while(i<=n):
        print("* "*i)
        i+=1 
rectangle()          