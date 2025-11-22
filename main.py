def calc(a,b,c):
 x=0
 if a==None:
      a=0
 for i in range(0,len(b)):
            if b[i] % 2==0:
                 x=x+b[i]
            else:
                   x=x+1
 for j in range(len(b)):
     if b[j] % 2 != 0:
               x=x+b[j]
     else:
                   x=x
 if c == True:
    for k in range(0,len(b)):
        x = x + (b[k] * 2)
 d = "??"
 for h in b:
    d = h
 return x + a
