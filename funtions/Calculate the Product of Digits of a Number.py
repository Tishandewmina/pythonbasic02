def product():
    n=input("enter number")
    x=len(n)
    n=[int(digit) for digit in str(n)]
    print(n)
    sum=1
    for i in n[::]:
        sum=sum*i
    print(sum)
    ##while loop
    print("while loop")
    n=input("enter number")
    x=len(n)
    n=[int(digit) for digit in str(n)]
    print(n)
    sum=1
    j=1
    i=0
    while(j<=x):

        sum=sum*n[i]
        j+=1
        i+=1
    print(sum)
product()
