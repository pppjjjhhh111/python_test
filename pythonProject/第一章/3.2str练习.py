# 输入字符串，判断是否回文
# s=input("请输入回文句")
# if s==s[::-1]:
#     print(f"{s}是回文句")
# else:
#     print(f"{s}不是回文句")

#输入10个字符串，反转后全部转为大写，记录在列表中，把列表遍历输出出来
s=0
s2=[]
for i in range(2):
    s=input(f"请输入{i+1}字符串")
    # s=s[::-1]--->
    s2.append(s[::-1].upper())
for i in s2:
    print(i)

print(s2)


