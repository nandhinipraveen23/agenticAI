import re

s="py,tho!n is a pro,gr,amm,ing la!ng,uage"
 

words=re.split(r"[! ,]",s)
print(words)
print(len(words))
print(type(words))
