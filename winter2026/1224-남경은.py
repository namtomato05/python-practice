# 4장 반복문

for i in range(5):
    print(i, 'welcome to everyone!!')

print(list(range(5)))
print(list(range(0, 5)))
print(list(range(0, 5, 1)))
print(list(range(0, 5, 2)))
print(list(range(2, 5)))
print(list(range(0, 10, 2)))
print(list(range(1, 10, 2)))
print(list(range(-2, -10, -2)))

# LAB 4-2 ----------
print(list(range(1, 101)))
print()
print(list(range(2, 101, 2)))
print()
print(list(range(1, 101, 2)))
print()
print(list(range(-1, -101, -1)))

# 코드 4-5 ----------
for i in range(5):
    print(i, end = ' ')
for i in range(0, 5):
    print(i, end = ' ')

# 코드 4-6 ----------
for i in range(5):
    print(i, end = ' ')
print()
for i in range(0, 5):
    print(i, end = ' ')
print()

# 코드 4-7 ----------
for i in range(2, 5):
    print(i, end = ' ')
print()

for i in range(0, 10, 2):
    print(i, end = ' ')
print()

for i in range(-2, -10, -2):
    print(i, end = ' ')
print()

# 코드 4-8 ----------
s = 0
for i in range(1, 11):
    s = s + i
print('1에서 10까지의 합:', s)

s = 0
for i in range(1, 11):
    s = s * i
    print(s) #초기값이 0이라서 결과가 모두 0으로 나온다.

# 코드 4-9 ----------
s = 0
for i in range(1, 11):
    s = s + i
    print('i = {}, s = {}'.format(i, s))
print('1에서 10까지의 합:', s)

s = 0
for i in range(1, 11):
    s = s + i
    print(f'i = {i}, s = {s}')
print('1에서 10까지의 합:', s)

# LAB 4-3 ----------
#(1)
s = 0
for i in range(1, 101):
    s = s + i
print(s)
#(2)
s = 0
for i in range(2, 101, 2):
    s = s + i
print(s)
#(3)
s = 0
for i in range(1, 101, 2):
    s = s + i
print(s)

# 코드 4-10 ----------
n = int(input('합계를 구할 수를 입력하세요 : '))
s = 0
for i in range(0, n):
    s = s+(i+1)
print('1부터 {}까지의 합은 {}'.format(n, s))

# 코드 4-11 ----------
n = int(input('합계를 구할 수를 입력하세요 : '))
s = 0
for i in range(1, n+1):
    s = s+i
print('1부터 {}까지의 합은 {}'.format(n, s))

# 코드 4-12 ----------
n = int(input('수를 입력하세요 : '))
fact = 1
for i in range(1, n + 1):
    fact = fact * i
print(f'{n}! = {fact}')

# 코드 4-13, 14
numbers = [11, 22, 33, 44, 55, 66]
for n in numbers:
    print(n, end = ' ')
print()
f_numbers = [1.1, 2.5, 3.7, 5.6, 9.2, 11.3, 6.8]
for n in f_numbers:
    print(n, end = ' ')

# 코드 4-15 ----------
summer_fruits = ['수박', '참외', '체리', '포도']
for fruit in summer_fruits:
    print(fruit, end = ' ')

# 코드 4-16 ----------
numbers = [10, 20, 30, 40, 50]
s = 0
for n in numbers:
    s = s+n
print('리스트 항목 값의 합 :', s)

numbers = [10, 20, 30, 40, 50]
print(sum(numbers)) #내장함수 이용해서

print(sum(range(1, 11)))

st = 'Hello'
print(list(st)) #['H', 'e', 'l', 'l', 'o']

# 코드 4-18 ----------
for ch in 'Hello':
    print(ch, end = ' ')
print()
for ch in 'Hello':
    print(ch)
    
# 코드 4-19 ----------
for i in range(2, 10):
    for j in range(1, 10):
        print(f'{i}*{j}={i*j:2d}', end = '  ')
    print()
print()

for j in range(1, 10):
    for i in range(2, 10):
        print(f'{i}*{j}={i*j:2d}', end = ' ')
    print()

# 코드 4-21 ----------
for i in range(7):
    print(' ' * i, '#')

# LAB 4-4 ----------
for i in range(7):
    for j in range(6-i):
        print(' ', end = '')
    print('#')

# 코드 4-22 ----------
for i in range(1, 6):
    for j in range(5-i):
        print(' ', end = '')

    for j in range(2*i-1):
        print('+', end = '')
    print()

n = int(input('숫자 입력 : '))
for i in range(1, n+1):
    for j in range((n)-i):
        print(' ', end = '')

    for j in range(2*i-1):
        print('+', end = '')
    print()

n = int(input('숫자 입력 : '))
#위
for i in range(1, n+1):
    for j in range((n)-i):
        print(' ', end = '')
    for j in range(2*i-1):
        print('+', end = '')
    print()
#아래 
for i in range(n-1, 0, -1):
    for j in range(n-i):
        print(' ', end='')
    for j in range(2*i-1):
        print('+', end = '')
    print()

# 간소화한 코드
n = int(input('숫자 입력 : '))
#위
for j in range(n):
    print(' '*(n-j-1), end='')
    print((2*j+1)*'+')

#아래
for j in range(n-1, -1, -1):
    print(' '*(n-j-1), end='')
    print((2*j+1)*'+')


n = int(input('수를 입력하세요 : '))
is_prime = True
for num in range(2, n):
    if n%num == 0:
        is_prime = False
print(n, 'is prime :', is_prime)

# 코드 4-26 ----------
primes = []

for n in range(2, 101):
    is_prime = True
    for num in range(2, n):
        if n%num == 0:
            is_prime = False

    if is_prime:
        primes.append(n)
print(primes)

# 코드 4-28 ----------
i = 0
while i < 5:
    print('welcome')
    i+=1

# 코드 4-30 ----------
selected = None
while selected not in ['가위', '바위', '보']:
    selected = input('가위, 바위, 보 중에서 선택하세요> ')
print('선택한 값은:', selected)

# 코드 4-31 ----------
n = -1
while n <=0:
    n = int(input('합계를 구할 양의 정수를 입력하세요 : '))
s = 0
for i in range(1, n+1):
    s = s+i
print(f'1부터 {n}까지의 합은 {s}')

# 코드 4-33 ----------
st = 'Programming'
for ch in st:
    if ch in ['a', 'e', 'i', 'o', 'u']:
        break
    print(ch)
print('The end')
print()

st = 'Programming'
for ch in st:
    if ch in ['a', 'e', 'i', 'o', 'u']:
        continue
    print(ch)
print('The end')














