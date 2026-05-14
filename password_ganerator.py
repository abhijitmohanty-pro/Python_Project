import  string 
import random
lng=int(input("give length of paassword : "))
s1=string.ascii_uppercase
s2=string.ascii_lowercase
s3=string.punctuation
s4=string.digits
s=[]
s.extend(list(s1))
s.extend(list(s2))
s.extend(list(s3))
s.extend(list(s4))
print("".join(random.sample(s,lng)))

