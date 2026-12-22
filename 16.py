import re

s="java,python-react angular:Node"
 

words=re.split(r"[,-:]",s)
print(words)
print(len(words))
print(type(words))
