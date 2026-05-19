# i=0
# s=[]
# while i<10:
#     num=int(input(f"请输入第{i+1}个数字"))
#     s.append(num)
#     i=i+1

# for i in range(10):
#     num = int(input(f"请输入第{i + 1}个数字"))
#     s.append(num)

# print(s)
# s.sort()
# print(f"max={max(s)}")
# print(f"min={min(s)}")
# print(f"平均值={sum(s)/len(s)}")

#----------------------------------------------------------------------------------
# num_list1 = [19, 23, 54, 64, 875, 20, 109, 232, 123, 54]
# num_list2 = [55, 80, 72, 35, 60, 123, 54, 29, 91]
#
# # for num in num_list2:
# #     num_list1.append(num)
# #print(num_list1)
#
# num_list = []
# # num_list=[*num_list1,*num_list2]
# num_list=num_list1+num_list2
# print(num_list)
#
#
#
# num_list3 = []
#
# for i in num_list:
#     if i not in num_list3:#(in运算符，返回的结果是布尔值)
#         num_list3.append(i)
# print(num_list3)

#--------------------------------------------------------------------------------
# s=[]
# for i in range(1,21):
#     s.append(i**2)
# print(s)
#list推导式 按照一定的规则快速生成一个列表的方法-->[要插入的值for i in 序列/列表]
s2=[num**2 for num in range(1,21)]
print(s2)
#list推导式2 按照一定的规则快速生成一个列表的方法-->[要插入的值for i in 序列/列表 if 条件]
# s1=[]
# for i in s2:
#     if i%2==0:
#         s1.append(i)
# print(s1)
s1=[i for i in s2 if i%2==0]
print(s1)

