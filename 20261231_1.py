def sumbit_assignment(on_time,late_time,has_comment,penalty):
    if not on_time and late_min >= 60:
        return'F'
    score = 100
    
    if not on_time:
        score-=(late_min//10)*5
    
    if has_comment:
        score+=5
        
    valid_penalty = min(max(penalty,0),10)
    score-=valid_penalty
    
    if score>=90:
        return'A'
    elif score>=80:
        return'B'
    elif score>=70:
        return'C'
    elif score>=60:
        return'D'
    else:
        return'F'
    
print(sumbit_assignment(True,0,True,0))
