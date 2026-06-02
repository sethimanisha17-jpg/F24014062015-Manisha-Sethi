s1=int(input("secure mark in physics:"))
s2=int(input("secure mark in math:"))
s3=int(input("secure mark in chemistry:"))
s4=int(input("secure mark in english:"))
s5=int(input("secure mark in bio:"))
total=s1+s2+s3+s4+s5
percentage=total/5

print("Total marks secure=",total)
print("percentage=",percentage)
if percentage >=30:
    print("pass")
else:
    print("fail")
