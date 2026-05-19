# 选修足球学生名单
football_set = {"王林", "曾牛", "徐立国", "遁天", "天运子", "韩立", "厉飞雨", "乌丑", "紫灵"}
# 选修篮球学生名单
basketball_set = {"张铁", "墨居仁","王林", "姜老道", "曾牛", "王蝉", "韩立", "天运子", "李化元", "厉飞雨", "云露"}
# 选修法语学生名单
french_set = {"许木", "王卓", "十三", "虎咆", "姜老道", "天运子",  "红蝶", "厉飞雨", "韩立", "曾牛"}
# 选修艺术学生名单
art_set = { "遁天", "天运子", "韩立", "虎咆", "姜老道", "紫灵"}
#1.找出同时选修法语和艺术的学生
print(french_set.intersection(art_set))
print(french_set & art_set)
#2.找出同时选修四门课的学生
set1=french_set.intersection(art_set)
set2=football_set.intersection(basketball_set)
print(set1.intersection(set2))
print(football_set & basketball_set &football_set &art_set)
#3.找出选修了足球但是没有选修篮球的学生
print(football_set.difference(basketball_set))
print(football_set - basketball_set)
#集合推导式--->快速构建集合，语法{要往集合中添加的数据 for s in set1 if 条件}
#4.统计每一个学生选修的课程数量
all_set=football_set.union(basketball_set).union(art_set).union(french_set)
#相当于all_set=f.. | b.. |(用竖线也能起一个取并集的效果）
all_list=[*football_set,*basketball_set,*art_set,*french_set]
for i in all_set:
    num_lesson=all_list.count(i)
    print(f"{i}选修了{num_lesson}门课")