a,b = 7,7
print("=== odd hunting ===")
print("a^a: ", a^a)
print("a^0: ", a^0)
print("equal (xor): ", (a^b) == 0)
print()
arr=[3,5,3,5,9]
result=0
for n in arr:
    result ^= n
print("xor of", arr, "result: ", result)
print()
nums=[4,7,4,2,7,2,9]
res=0
for n in nums:
    res ^= n
print("odd occurrence: ", res)
print()
pair = [3,9,3,5,5,7]
xab=0
for n in pair:
    xab ^= n
print("xor of pair: ", xab,"->",bin(xab))
print()

setbit = xab&-xab
x,y = 0,0
for n in pair:
    if n&setbit:
        x ^= n
    else:
        y ^= n
print("two odd occurrences: ", x,"and", y)