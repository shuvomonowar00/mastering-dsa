"""
    Print from Zero Up to N
"""

def print_the_number(n):
    if n < 1: # Base Case
        return
    print(n)
    print_the_number(n-1)

if __name__ == "__main__":
    n = int(input('Enter the number: '))
    print_the_number(n)