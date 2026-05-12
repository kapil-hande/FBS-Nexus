import re

Data="""101 rohan 23 rohan@gmail.com
102 suhas 21 suhas.p@yahoo.com
103 mayur 25 mayru.s@rediffmail.co.in"""

pattern = r"\w+\.*\w*@\w+\.\w+\.*\w*"

res=re.findall(pattern , Data)

print(res)