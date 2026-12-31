score = 100
print(score)

a = 10; b = 3
print(a + b)
print(a - b)

print(a / b) # 나눈 전체 결과
print(a // b) # 몫
print(a % b) # 나머지

print(a * b) # 곱
print('-' * 10) # 문자열의 경우 반복한다.
print(2 ** 10) # 승수

print('a > b : ', a > b)
print('a < b : ', a < b)
print('a == b : ', a == b)
print('a != b : ', a != b)
print('-' * 10)

a = 10; b = 3; c = 20; d = 5
print(a > b and c > d) # True
print(a < b and c > d) # False
print(a > b or c > d) # T
print(a < b or c > d) # T
print(a < b or c < d) # F
print( not (a > b) )
print('-' * 10)

year = 2026; month = 12; day = 31
print(year, month, day)
print(year, month, day, sep='-')
print(year, month, day, end=' @@@')
print(year, month, day)

# 문제1) 국어, 영어, 수학 점수의 총점과 평균을 구하시오
# 평균은 소수점 둘째자리까지 반올림하여 출력하라
# 총점: tot, 평균: avg
# 중요: input() 함수로 입력받은 모든 값은 문자열이 된다.
# kor = int(input('국어 점수 입력: '))
# eng = int(input('영어 점수 입력: '))
# mat = int(input('수학 점수 입력: '))
# tot = kor + eng + mat
# avg = tot / 3
#
# print('국어:', kor)
# print('영어:', eng)
# print('수학:', mat)
# print('총점:', tot)
# print('평균:', avg)
# print('평균:', round(avg, 2))
# print('%.2f' % avg) # % 문자열 사용
# print('{:.2f}'.format(avg)) # format() 함수 사용
# print(f'{avg:.2f}') # f문자열 사용

# 문제2) 과일이름, 과일가격, 구매수량을 입력하여, 출력하시오.
# 총구매금액을 출력하시오.
# name, price, count, tot

name = input('과일 이름을 입력하시오: ')
price = int(input('과일 가격을 입력하시오: '))
count = int(input('구매 수량을 입력하시오: '))
tot = price * count

print('과일이름:', name)
print('과일가격:', price)
print('과일수량:', count)
print('총 구매 금액 :', tot)