#키 입력
weight=float(input("키를 입력하시오 :"))

#135미만은 탑승 불가
if weight < 135:
    print("탑승 불가능")
    
#135이상은 탑승 가능
if weight>=135:
    print("탑승 가능")
