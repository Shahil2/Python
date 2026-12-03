# num=list(map(int,input("Enter 5 input values:").split()))
# print(num)

list=[]
limit=0
# for i in range(5):
#     n=int(input("Enter number: "))
#     list.append(n)
#     list.insert(i,n)
# print(list)
# for i in list:
#     print(i)
while limit!=5:
    num=int(input("Enter number:"))
    # list.append(num)
    list.insert(limit, num)
    limit+=1
print(list)
limit=0
while limit!=5:
    print(list[limit])
    limit+=1
