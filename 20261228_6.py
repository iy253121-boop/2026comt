#정수 n,k값 입력
n = int(input("n값을 입력하시오 : "))
k = int(input("k값을 입력하시오 : "))

#1부터 n까지의 k배수 출력
count = 0
for i in range(1, n + 1, 1):
    if i % k == 0:
        count = count + 1
print("N=",n,"이고","K=",k,"이면", "Count는",count,"이다")

