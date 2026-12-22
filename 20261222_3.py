num1=float(input("Square의 한변의 길이 : "))

num2=float(input("Rectangle의 밑변의 길이 : "))
num3=float(input("Rectangle의 높이의 길이 : "))

num4=float(input("Triangle의 밑변의 길이 : "))
num5=float(input("Triangle의 높이의 길이 : "))

num6=float(input("Parallelogram의 밑변의 길이 : "))
num7=float(input("Parallelogram의 높이의 길이 : "))

num8=float(input("Trapezoid의 윗변의 길이 : "))
num9=float(input("Trapezoid의 밑변의 길이 : "))
num10=float(input("Trapezoid의 높이의 길이 : "))

num11=float(input("Rectangle box의 밑변의 길이 : "))
num12=float(input("Rectangle box의 높이의 길이 : "))
num13=float(input("Rectangle box의 옆변의 길이 : "))

num14=float(input("Cube의 한변의 길이 : "))

num15=float(input("큰Circular ring의 반지름 : "))
num16=float(input("작은Circular ring의 반지름 : "))


a=num1**2
b=num2*num3
c=(num4*num5)/2
d=num6*num7
e=((num8+num9)*num10)/2
f=2*num11*num12+2*num11*num13+2*num12*num13
g=6*num14**2
h=3.14*(num15**2-num16**2)

print("Square의 한변의 길이는",num1,"이고 넓이는",a,"이다")

print("Rectangle의 밑변의 길이는",num2,"이고 높이의 길이는",num3,"이므로","넓이는 ",b,"이다")

print("Triangle의 밑변의 길이는",num4,"이고 높이의 길이는",num5,"이므로","넓이는 ",c,"이다")

print("Parallelogram의 밑변의 길이는",num6,"이고 높이의 길이는",num7,"이므","넓이는 ",d,"이다")

print("Trapezoid의 윗변의 길이는",num8,"이고 밑변의 길이는",num9,"이며","높이는", num10, "이므로", "넓이는 ",e,"이다")

print("Rectangle box의 밑변의 길이는",num11,"이고 옆변의 길이는",num13,"이며","높이는", num12, "이므로", "넓이는 ",f,"이다")

print("Cube의 한변의 길이는",num14,"이고 넓이는",g,"이다")

print("큰Circular ring의 반지름의 길이는",num15,"이고 작은Circular ring의 반지름의 길이는",num16,"이므로","넓이는 ",h,"이다")



