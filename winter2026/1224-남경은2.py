# 4장 반복문 연습문제

# <4.1> ----------
n = 1
while n < 10:
    print(f'2 * {n} = {2 * n}')
    n += 1
print()

n = 1
for i in range(1, 10):
    print(f'2 * {i} = {2 * i}')

# <4.2> ----------
n = int(input('1에서 9까지의 수를 입력하세요 : '))
while n < 1 or n > 9:
    n = int(input('1에서 9까지의 수를 다시 입력하세요 : '))
for i in range(1, 10):
    print(f'{n} * {i} = {n * i}')

# <4.3> ----------
#(1)
for i in range(3):
    print('Python ')
    print('is ')
    print('FUN! ')
print()
#(2)
for i in range(3):
    print('Python ')
    print('is ')
print('FUN! ')
print()
#(3)
for i in range(3):
    print('Python ')
print('is ')
print('FUN! ')

# <4.4> ----------
print('맛나 식당에 오신 것을 환영합니다. 메뉴는 다음과 같습니다.')
print('1) 햄버거')
print('2) 치킨')
print('3) 피자')

menu = int(input('1에서 3까지의 메뉴를 선택하세요 : '))

while menu < 1 or menu > 3:
    menu = int(input('메뉴를 다시 입력하세요: '))

if menu == 1:
    print('햄버거를 선택하였습니다.')
elif menu == 2:
    print('치킨을 선택하였습니다.')
else:
    print('피자를 선택하였습니다.')

# <4.5> ----------
print('맛나 식당에 오신 것을 환영합니다. 메뉴는 다음과 같습니다.')
print('- 햄버거(입력 b)')
print('- 치킨(입력 c)')
print('- 피자(입력 p)')

menu = input('메뉴를 선택하세요(알파벳 b, c, p 입력) : ')

while menu != 'b' and menu != 'c' and menu != 'p':
    menu = input('메뉴를 다시 입력하세요(알파벳 b, c, p 입력) : ')

if menu == 'b':
    print('햄버거를 선택하였습니다.')
elif menu == 'c':
    print('치킨을 선택하였습니다.')
else:
    print('피자를 선택하였습니다.')

# <4.6> ----------
n = int(input('숫자를 입력하세요 : '))

for i in range(1, n + 1):
    for j in range(n - i):
        print(' ', end='')
    for j in range(i):
        print('*', end='')
    print()

# <4.7> ----------
n = int(input('숫자를 입력하세요 : '))

is_prime = True 

if n < 2:                          
    is_prime = False
elif n % 2 == 0 and n != 2:
    is_prime = False
else:
    for i in range(3, n, 2):
        if n % i == 0:
            is_prime = False
            break

if is_prime:
    print(f'{n}는 소수입니다')
else:
    print(f'{n}는 소수가 아닙니다')

# <4.8> ----------
for n in range(2, 13):
    is_prime = True
    if n % 2 == 0 and n != 2:
        is_prime = False
    else:
        for i in range(3, n, 2):
            if n % i == 0:
                is_prime = False
                break

    if is_prime:
        print(n, ': 소수')
    else:
        print(n, ': 합성수')

# <4.9> ----------
n = int(input('숫자를 입력하세요 : '))

total = 0
for i in range(1, n + 1):
    total += i ** 2

print(f'결과는 {total}입니다.')

# <4.10> ----------
n = int(input('숫자를 입력하세요 : '))

total = 0
for i in range(1, n + 1):
    total += (1 / i) ** 2

print(f'결과는 {total}입니다.')

# <4.11> ----------
depth = 30
pos = 0 
day = 0 

while True:
    day += 1
    pos += 7                       
    print('day:', day, '\t달팽이의 위치 :', pos, '미터')
    if pos >= depth:            
        break
    pos -= 5                    

print(f'우물을 탈출하는 데 걸린 날은 {day}일입니다.')

# <4.12> ----------
n = int(input('n을 입력하시오 : '))

for i in range(n):                  
    for j in range(n):  
        if i % 2 == 0:              
            num = i * n + j + 1
        else:                       
            num = i * n + (n - j)
        print('{:3d}'.format(num), end='')
    print()

# <4.13> ----------
print('세 자리의 암스트롱 수 :', end=' ')
for n in range(100, 1000):
    a = n // 100          
    b = n // 10 % 10      
    c = n % 10            
    if a**3 + b**3 + c**3 == n:
        print(n, end=' ')
print()

# <4.14> ----------
n = int(input('정수를 입력하시오 : '))

temp = n
rev = 0           
while temp > 0:
    rev = rev * 10 + temp % 10   
    temp = temp // 10            

if rev == n:
    print(f'{n}은(는) 거꾸로 정수입니다.')
else:
    print(f'{n}은(는) 거꾸로 정수가 아닙니다.')

# <4.15> ----------
x = 500

while True:
    amount = int(input('충전 또는 사용한 연료를 +/- 기호와 함께 입력하시오: '))
    x += amount
    print(f'현재 탱크양은 {x} 입니다.')
    if x < 500 * 0.1:
        print('경고 : 연료가 10% 미만이니 충전하세요!')
        break

# <4.16> ----------
print('1)덧셈 2)뺄셈 3)곱셈 4)나눗셈')
n = int(input('어떤 연산을 원하는지 번호를 입력하세요: '))

if n < 1 or n > 4:
    print('잘못 입력하였습니다.')
else:
    print('연산을 원하는 숫자 두 개를 입력하세요')
    a = int(input())
    b = int(input())
    if n == 1:
        print(a, '+', b, '=', a + b)
    elif n == 2:
        print(a, '-', b, '=', a - b)
    elif n == 3:
        print(a, '*', b, '=', a * b)
    else:
        print(a, '/', b, '=', a / b)

# <4.17> ----------
def div_sum(n):                 
    if n == 1:
        return 0
    total = 1                   
    i = 2
    while i * i <= n:           
        if n % i == 0:
            total += i          
            if i != n // i:
                total += n // i 
        i += 1
    return total

for a in range(1, 20001):
    b = div_sum(a)
    if b != a and div_sum(b) == a:
        print(f'{a}의 친화수 {b}')











