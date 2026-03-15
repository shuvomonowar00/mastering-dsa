fnl = []
memo = {}
def fn(n: int):
    if n in memo:
        return memo[n]
    if n == 0 or n == 1:
        fnl.append(n)
        return n
    itm = fn(n-1) + fn(n-2)
    fnl.append(itm)
    memo[n] = itm
    return itm

fn(5)
print(fnl)