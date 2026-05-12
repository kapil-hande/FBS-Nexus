import re 

Data="""FirstBit Solution is an Educational & placement institute 
and firstbit soultions is located at fc road pune - 2026"""

pattern = r"\d"

res = re.sub(pattern , "*", Data)

print(res)