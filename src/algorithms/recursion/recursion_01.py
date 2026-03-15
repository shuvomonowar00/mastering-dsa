# Write a program to add 

# Recursive Function
def addition(n):
    # Base Case
    if n == 1:
        return 1
    
    return n+addition(n-1)

n = int(input('Enter number: '))
print(addition(n))
