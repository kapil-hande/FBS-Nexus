import re 

Data=" FirstBit Solution is an Educational & placement institute" 
"and firstbit soultions is located at fc road pune - 2026"

pattern = r"[A-Za-z]+" 

res= re.search(pattern , Data)

print(res.group())
print(res.span())