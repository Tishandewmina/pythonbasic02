def palindrome():
    n=input("enter the input  ").upper()
    if(n[::]==n[::-1]):
        print("Palindrome ")
    else:
        print(" not a Palindrome")
palindrome()            