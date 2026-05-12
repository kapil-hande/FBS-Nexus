import re 
Data="""FirstBit Solution is an Educational and placement institute 
and firstbit soultions is located at fc road pune"""

#row string 
pattern=re.compile(r"Firstbit")

res=re.findall(pattern, Data)

print(len(res))