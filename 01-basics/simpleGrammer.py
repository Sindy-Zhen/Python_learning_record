# # 循环里的else

# for n in range(2, 10):
# 	for x in range(2, n//2):
# 		if n%x == 0 :
# 			print(x, " = ", x, "*", n/x)
# 			break
# 	else:
# 		print(n, " is A prime number.")
# print(n, " is B prime number.")

# # 函数的定义
# def print_fib(n):
#     """打印<n的斐波那契数"""
#     result = []
#     a, b = 1,1
#     while a<n :
#         result.append(a)
#         # print(a,end = " ")
#         a, b = b, a+b
#     return result
# fib = print_fib(100)
# print('\n',fib)

# # 循环联系 乘法表
# def print_multi_table():
#     """乘法表打印"""
#     for a in range(1,10):
#         for b in range(a,10):
#             print(a,"*",b,"=",a*b,end = " ")
#         print("\n")
    
# print_multi_table()
