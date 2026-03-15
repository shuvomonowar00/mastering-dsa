"""
    Print a string in reverse order through recursion
"""

def printString(word: str) -> str:
    n = len(word)-1
    def recPrintStr(n):
        if n < 0: # Base case
            return ""
        return word[n]+recPrintStr(n-1)
    return recPrintStr(n)

print(printString("Monowar Hossain Shuvo"))