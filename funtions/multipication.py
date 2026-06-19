def multipication():
    n=int(input("enter the number  "))
    for j in range(1,11):
        z=j*n
        k=("{}*{}={}").format(j,n,z)
        print(k)
    ##while loop
    print("while loop")
    n=int(input("enter the number  "))
    l=1
    while(l<=10):
        x=l*n
        s=("{}*{}={}").format(l,n,x)
        print(s)
        l+=1
multipication()        
