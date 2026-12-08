#1
def rectangle(length,width):
    area = length * width
    perimeter = 2*(length+width)
    return area,perimeter
print(rectangle(5,3))
area,perimeter = rectangle(10,4)
print(area,perimeter)
#2
def total_marks(*marks):
    total = sum(marks)
    count = len(marks)
    if count ==0:
        return 0,0,0
    average = total / count
    return total,count,average
print(total_marks(30,40,50))
print(total_marks(20))
print(total_marks())
#3
def discount_price(price,discount=10):
    final_price =price - (price*discount/100)
    return final_price
print(discount_price(1000))
print(discount_price(1000,25))
print(discount_price(discount=50,price=800))
#4
def is_prime(n):
    if n<=1:
        return False
    for i in range(2,n):
        if n % i ==0:
            return False
    return True
def primes_in_range(a, b):
    primes = []

    for i in range(a, b + 1):
        if is_prime(i):
            primes.append(i)
    return primes
print(primes_in_range(10, 30))
print(primes_in_range(24, 28))
#5
x = 10
y = 1

def f():
    x = 5
    return x * 2

def g():
    global x
    x = x + 1

def h(n):
    n = n + 100
    return n

print(f())
print(x)

g()
print(x)

print(h(y))
print(y)
#6
def sum_digits(n):
    if n == 0:
        return 0

    return (n % 10) + sum_digits(n // 10)


print(sum_digits(4253))
print(sum_digits(7))
#7
def power(base, exp):

    # Base case
    if exp == 0:
        return 1

    # Recursive case
    return base * power(base, exp - 1)


print(power(2, 5))
print(power(5, 0))
print(power(3, 4))
#8
count = 0

def fib(n):
    global count
    count = count + 1

    if n == 0:
        return 0

    if n == 1:
        return 1

    return fib(n - 1) + fib(n - 2)


result = []

for i in range(8):
    result.append(fib(i))

print(result)

count = 0
answer = fib(4)

print("fib(4) =", answer, "using", count, "calls")
#9
def rev(s):
    if len(s) == 0:
        return ""

    return rev(s[1:]) + s[0]


def is_pal(s):
    if len(s) <= 1:
        return True

    if s[0] != s[-1]:
        return False

    return is_pal(s[1:-1])


print(rev("python"))

print(is_pal("madam"))
print(is_pal("level"))
print(is_pal("hello"))