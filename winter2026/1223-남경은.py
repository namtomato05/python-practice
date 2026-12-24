'''
age = int(input('나이를 입력하세요 : '))
if age < 20:
    print('청소년 할인')
    
walk = int(input('걸음 수 : '))
if walk >=1000:
    print('목표 달성')

    
# <LAB 3-1> ----------
num_a = int(input('num_a값을 입력 : '))
num_b = int(input('num_b값을 입력 : '))
if num_a == num_b:
    print('두 값이 일치합니다.')
if num_a !=num_b:
    print('두 값이 일치하지 않습니다.')


a, b = 100, 200
if (a == b):
    print(f'num_a={a}, num_b={b}')
    print('두 값이 일치합니다')
a, b = 300, 300
if (a == b):
    print(f'num_a={a}, num_b={b}')
    print('두 값이 일치합니다')

# <코드 3-7> ----------
number = int(input('정수를 입력하세요 : '))
if number % 3 == 0 and number % 5 ==0:
    print(number, '은(는) 3의 배수이면서 5의 배수입니다.')
    
# <LAB 3-2> ----------
#(1)
n = int(input('정수를 입력하세요 : '))
print('n =', n)
if n % 2 == 0:
    print(n, '은(는) 짝수입니다.')
   
#(2)
n = int(input('정수를 입력하세요 : '))
if n > 0:
    print('n =', n)
    print(n, '은(는) 자연수입니다.')

if n < 0:
    print('x =', n)

# <코드 3-12> ----------
num = 100
if num <0:
    print(num, '은(는) 음수입니다.')
else:
    print(num, '은(는) 음수가 아닙니다.')
    if num % 2 == 0:
        print(num, '은(는 짝수입니다.')
    else:
        print(num, '은(는) 홀수입니다.')

# <LAB 3-3> ----------
#(1)
game_score = int(input('게임점수를 입력하시오 : '))
print('game_score =', game_score)
if game_score >=1000:
    print('고수입니다.')
else:
    print('입문자입니다.')

#(2)
n = int(input('당신은 성인인가요(성인이면 1, 미성년이면 0) : '))
if n == 0:
    print('당신은 미성년자입니다.')
else:
    a = int(input('결혼을 하셨나요(기혼이면 1, 미혼이면0) : '))
    if a == 1:
        print('당신은 결혼한 성인입니다.')
    else:
        print('당신은 결혼하지 않은 성인입니다.')

# <코드 3-13> ----------
#(1)
a = int(input('a를 입력 : '))
b = int(input('b를 입력 : '))
if (a%2==0)and(b%2==0):
    print('두 수 모두 짝수입니다.')
if (a%2==0)or(b%2==0):
    print('두 수 중 하나 이상이 짝수입니다.')

#(2)
a = int(input('a를 입력 : '))
b = int(input('b를 입력 : '))
if (a%2==0)and(b%2==0):
    print('두 수 모두 짝수입니다.')
else: 
    print('두 수 중 하나 이상이 짝수입니다.')

# <LAB 3-4> ----------
#(1)
num = 2
if num >=1 and num <=10:
    print(True)
print('\n')
#(2)
age = int(input('나이를 입력하세요 : '))
if age >10 and age <19:
    print('청소년입니다.')

# <코드 3-14> ----------
year = int(input('연도: '))
leap_year = (year % 4 == 0 and year % 100 != 0) or (year % 400 == 0)
print(leap_year)

# <코드 3-17> ----------
score = int(input('점수 입력 : '))
if score >= 90:
    grade = 'A'
elif score >= 80:
    grade = 'B'
elif score >= 70:
    grade = 'C'
elif score >= 60:
    grade = 'D'
else: # 그 외의 경우 
    grade = 'F'
print('당신의 등급은 :', grade)

# <LAB 3-5> ----------
#(1)
speed = int(input('자동차 속도를 입력하세요(단위: km/h): '))
if speed >= 100:
    print('고속')
elif speed >= 60:
    print('중속')
else:
    print('저속')
'''
#(2)
mic = int(input('미세먼지 농도를 입력하세요(단위: microgram/m^3): '))
if mic >= 76:
    print('매우 나쁨')
elif mic >= 36:
    print('나쁨')
elif mic >= 16:
    print('보통')
else:
    print('좋음')






