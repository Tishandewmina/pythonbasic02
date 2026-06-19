def sqare():
    n=int(input("enter the number of rows "))
    for i in range(n,0,-1):
        print("* "*i)
    ##while loop
    print("while loop")
    n=int(input("enter the number of rows "))
    i=n
    while(i>=1):
        print("* "*i)
        i-=1
sqare()           