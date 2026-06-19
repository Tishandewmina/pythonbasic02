def sumn():
    n=int(input("enter the number  "))
    sum=0
    for i in range(1,n+1):
        sum=sum+i
    print(sum)
    ##while loop
    print("while loop")
    n=int(input("enter the number  "))
    sum1=0
    j=1
    while(j<=n):
        sum1=sum1+j
        j+=1
    print(sum1)
sumn()            