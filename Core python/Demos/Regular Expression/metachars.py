import re 

Data="""FirstBit Solution is an Educational & placement institute 
and firstbit soultions is located at fc road pune - 2026"""

#\w alphanumeric 
pattern = r"\w"

#\W - except alphanumeric 
pattern = r"\W"

#\d - digits 
pattern = r"\d"
res= re.findall(pattern,Data)
print(res)

#\D - except digits 
pattern = r"\D"

#\s - space, \n, \t 
pattern = r"\s"

#\S - except space, \n, \t
pattern = r'\s'

# {} - exactly occurences
pattern = r"\w{2}"

# + - 1 or more occurence 
pattern = r"\w+"

# ? - 0 or 1 occurence 
pattern = r"\w?" 

res= re.findall(pattern,Data)


print(res)
