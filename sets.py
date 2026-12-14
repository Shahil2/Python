# s1={10,20,30,40,50,60,70}
# print(s1)
# s2={10,11.9,"Amar"}
# print(s2)
# print(type(s2))
# s3={10,20,30,10,20,30,40}
# print(s3)
# s4={}
# print(type(s4))
# s5={10,20,30,40}
# print(s5[1])
# print(s5[:3])

# enumerate Fuction
# s1={10,20,30,40,}
# for i,j in enumerate(s1):
#     print(i,j)

# empty set
s=set()
print(type(s))
i=0
while i<=4:
    num=int(input("Enter a num"))
    s.add(num)
    i+=1
print(s)
s.update([60,70])
print(s)
s.discard(50)
print(s)