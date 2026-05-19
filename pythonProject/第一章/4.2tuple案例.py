Students=(
    ("S001", "王林", 82, 92, 78),
    ("S002", "李慕婉", 95, 88, 95),
    ("S003", "十三", 78, 85, 82),
    ("S004", "曾牛", 88, 79, 91),
    ("S005", "周轶", 95, 96, 89),
    ("S006", "王卓", 76, 82, 77),
    ("S007", "红蝶", 89, 91, 94),
    ("S008", "徐立国", 75, 69, 82),
    ("S009", "许木", 86, 89, 98),
    ("S010", "遮天", 66, 59, 72)
)
# 计算每个学生的总分、各科平均分，然后一并输出出来。
print("number  name total_score avg_score ")
#方法一：
# for i in Students:
#     total=i[2]+i[3]+i[4]
#     avg=total/3
#     print(f"{i[0]} \t {i[1]} \t {total} \t {avg:.1f}")
#方法二：
for number,name,c,m,e in Students:#用元组解包的方式
    total=c+m+e
    avg=total/3
    print(f"{number} \t {name} \t {total} \t {avg:.1f}")
print()
# 统计各科成绩的最低分、最高分、平均分，并输出。
Chinese_score=[num[2] for num in Students]
print(f"Chinese: Max:{max(Chinese_score)}  min:{min(Chinese_score)}  avg_Chinese:{sum(Chinese_score)/len(Students)}")
Maths_score=[num[3] for num in Students]
print(f"Maths:   Max:{max(Maths_score)}  min:{min(Maths_score)}  avg_Maths:{sum(Maths_score)/len(Students)}")
English_score=[num[4] for num in Students]
print(f"English: Max:{max(English_score)}  min:{min(English_score)}  avg_English:{sum(English_score)/len(Students)}")
print()
# 查找成绩优秀（平均分大于 90）的学生，并输出。
for i in Students:
    total=i[2]+i[3]+i[4]
    avg=total/3
    if avg>=90:
        print(f"{i[0]} {i[1]}是优秀学生，平均成绩是{avg:.1f}")