# print("Hello World!")
# print(type("Hello World!"))

# type()查看数据类型
# print(type(3.14))
# print(type(True))
# print(type(None))
# print(type(100))

# isinstance()查看数据是否为某数据类型 输出bool
# num=100
# print(isinstance(num,int))
# print(isinstance(num,float))

# s1="Hello " "sb"
# print(s1)

# s2="你好!"+"我想吃屎"
# a=1000000
# # print(s2)
# # 加号不能拼接非字符串，得加上str()
# print("你吃饭了吗"+s2+"吃"+str(a)+"吨屎")

# #  %s占位符
# name="椰子"
# num=10000
# food="shit"
# print("晚上好，我是%s,我想吃%s吨%s" %(name,num,food))
# # 通过f内容{变量/表达式}完成 ，记得加上fffffffffffff  such as
# adj="热气腾腾的"
# print(f"晚上好，我是{name}，我想每天都能吃上{num}吨{adj}{food}")

# input输入语句 语法 变量=input（提示信息） 无论键盘输入什么类型的数据，获取到的数=数据永远是 字符串类型
# a=input("椰子喜欢吃什么：")
# num=input("椰子喜欢吃多少：")
#
# print(f"椰子最喜欢{a}，每天至少吃{num}")

#算术运算符
# 除法 /  10/5=2.0是!!!!!小数!!!!!! n
# 整除 //
# 求模取余 %
# 幂指数 ** 10**3=10的三次方
# print(10/3)
# # 优先级 ** (* / // %)  + -
# x = float(input("x = "))
# y = float(input("y = "))
# print("x+y=",x+y)
# print("x-y=",x-y)

# num=3.00
# print(num**3)
# num**=num
# print(num)

# 逻辑运算符 and or not 相当于c语言的  && || !
# n=int(input("n的值是："))
# print(f"{n}的范围是在10-20之间吗：",n>=10 and n<=20)
# print(f"{n}的范围是在10-20之外吗：",n<10 or n>20)
# print(f"{n}的范围是在10-20之外吗：",not(n>=10 and n<=20))

# 流程控制语句
# if 要判断的条件:
#     条件成立时，要执行对应的操作
# if -- elif -- else

# num=int(input("今天有多少个薯饼?"))
# # if num < 3:
# #     print(f"薯饼今天吃{num}个薯饼")
# # if num>=3:
# #     num-=3
# #     print(f"薯饼今天吃3个薯饼,剩下{num}个明天吃")
# if num <=3:
#     print(f"薯饼今天吃{num}个薯饼")
# elif num>3:
#     num-=3
#     print(f"薯饼今天吃3个薯饼,剩下{num}个明天吃")

# 模式匹配 match...case 相当于C语言中的 switch case
# day =input("今天是星期几?")
# match day:
#     case "星期一":
#         print(f"今天是{day}")
#     case "星期二":
#         print(f"今天是{day}")
#     case "星期三":
#         print(f"今天是{day}")
#     case _:
#         print("今天是")

# 循环 while 条件表达式：
#         循环体语句

# i=0
# while i<10:
#     print("我是薯饼，今天拿到了xm5，好开心")
#     i=i+1
# else:
#     print("虽然我很开心，但是我还是很开心")

# str1=input("请输入字符串：")
# for i in str1: #i表示遍历出来的元素
#     print(i,end=" ")

# range(end)->获取一个从0开始，到end结束的数字序列（不含end本身）
# range(start,end)
# range(start,end,step) step是步长 range(0,10,2) =0 2 4 6 8
# total=0
# for i in range(102,500,3):
#     total+=i
# print(total)

# m=int(input("长："))
# n=int(input("宽："))
# for j in range(n):
#     for i in range(m):
#          print("*", end="  ")#print()自带换行效果
#     print()

#99乘法表
# for a in range(1,10):
#     for b in range(1,a+1):
#         print(f"{b} x {a} = {a*b}",end='  ')
#     print()

#break 只能出现在循环中，表示结束、跳出循环的含义
#continue 只能出现在循环中，表示中断本次循环，直接进入下一次循环
