num=int(input("N*N*N에서 N의 값을 입력하시오 : "))

a=num**3
print(num,"*",num,"*",num,"로 구성된 큐브의 전체 개수는",a,"개 이다")

b=a*6
print(num,"*",num,"*",num,"로 구성된 큐브의 전체 조각 면수는",b,"개 이다")

c=b-(num**2*6)
print(num,"*",num,"*",num,"로 구성된 큐브의 숨겨진 조각 면수는",c,"개 이다")

d=b-c
print(num,"*",num,"*",num,"로 구성된 큐브의 보이는 면에 스티커를 붙이기 위한 스티커 개수는 ",d,"개 이다")
