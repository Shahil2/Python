# a=int(input("Enter a number:"))
# b=int(input("Enter a number:"))
# try:
#     res=a/b
#     print(res)
# except Exception as e:
#     print("Error Occurred")
#

def fun1():
    print("Entering Fun1")
    try:
        fun2()
    except Exception as e:
        print("Error Occured in Fun1")
    print("Exiting Fun1")
def fun2():
    print("Entering Fun2")
    res=10/0
    print(res)
print("Pgm is started")
fun1()
print("Pgm ended")