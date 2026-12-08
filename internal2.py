for i in range(6,0,-1):
    for j in range(1, i + 1):
        print(j,end=" ")
    print()

#3
def average(*nums):
    return sum(nums)/len(nums)
print(average(10,20,30))
print(average(5))
#4
def factorial(n):
    if n ==0 or n==1:
        return 1
    else:
        return n*factorial(n-1)
print(factorial(4))
#6
word = "Apple"
count = {}
for i in word:
    count[i] = count.get(i,0)+1
print(count)
#7