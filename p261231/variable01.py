a = 10
print(a)
print(type(a)) # int(integer, 정수)

b = 3.14
print(b)
print(type(b)) # float(실수)

c = "hello"
print(c)
print(type(c)) # str(string, 문자열)

d = 'python'
print(d)
print(type(d))

################################

a = 10 # decimal(10진수)
print(a) # 10진수로 10

b = 0b1010 # b(binary, 2진수)
print(b) # 2진수로 10

c = 0o12 # o(octal, 8진수)
print(c) # 8진수로 10

d = 0xf # x(hexadecimal, 16진수)
print(d) # 16진수로 15

e = True
print(e, type(e))

# f = true # true는 문자열로 인식

# print(10 = 20)
print(10 == 20)

print(10)
print(bool(10))
print(bool(-10))
print(bool(3.14))
print(bool(0))
print("---------------------------------------")
print(bool('hello'))
print(bool('')) # False
print(bool(' ')) # True

###############################################

x = None
print(x)
print(bool(x)) # False

# 한글은 실행은 되지만 사용하지 않는다.
강아지 = 10
print(강아지)