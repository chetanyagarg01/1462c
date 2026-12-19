t=int(input())
for i in range (t): 
    x=int(input())
    if x>45: 
        print (-1) 
        continue
    d=[]
    a=9 
    while x>0: 
        b=min(a,x)
        d.append(b)
        x-=b
        a-=1 
    print (''.join(map(str,sorted(d))))



