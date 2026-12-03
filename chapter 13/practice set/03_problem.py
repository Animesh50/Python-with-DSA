def divisible5(n):
    if(n%5 == 0):
        return True
    return False

a = [1,2,3454,76575,755765, 8685,8788,543]

f = list(filter(divisible5, a))

print(f)