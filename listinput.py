# num=list(map(int,input("Enter 5 input values:").split()))
# print(num)

list=[]
limit=0
# for i in range(5):
#     n=int(input("Enter number: "))
#     list.append(n)
#     list.insert(i,n)
# print(list)
while limit!=5:
    num=int(input("Enter number:"))
    # list.append(num)
    list.insert(limit, num)
    limit+=1
print(list)