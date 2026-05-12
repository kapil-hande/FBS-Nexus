import re 

Data="""FirstBit Solution is an Educational & placement institute 
and firstbit soultions is located at fc road pune - 2026"""

pattern = r"[A-Za-z]+" 

res= re.finditer(pattern , Data)

#print (res)
for m in res:
    print(m)