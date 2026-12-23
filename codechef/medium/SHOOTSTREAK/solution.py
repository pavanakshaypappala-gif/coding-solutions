# cook your dish here
n = int(input())
for _ in range(n):
    x = int(input())
    y = input().strip()
    
    previous = False
    score = 0
    for shot in y:
        if shot == '1':
            score += 1
            if previous:
                score +=1
        previous = (shot == '1')
    
    print(score)