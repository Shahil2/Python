# Single Level Inheritance
class A:
    def disp_A(self):
        print("Inside A")
class B(A):
    def disp_B(self):
        print("Inside B")
ob=B()
ob.disp_A()
ob.disp_B()


# Multi-Level Inheritance
