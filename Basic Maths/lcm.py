a = int(input())
b = int(input())
x=a
y=b
while b != 0:
  a,b = b,a%b
print(x*y//a)