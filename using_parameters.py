# def func(x,n):
#     if n==0:
#         return
#     print(x)
#     func(x,n-1)
# func(15,4)
"'print 1 to N using to recursion'"
# def func(i,n):
#     if i>n:
#         return
#     print(i)
#     func(i+1,n)
# func(0,4)
'"Backtracking"'
# def func(i,n):
#     if i>n:
#         return
#     func(i+1,n)
#     print(i)
"'N to 1'"
def func(i,n):
    if i<n:
        return
    print(i)
    func(i-1,n)
func(5,1)
