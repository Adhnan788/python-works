def gcd(a, b):
    if b == 0:
        return a #Q10
    return gcd(b, a % b)
print(gcd(12,24))