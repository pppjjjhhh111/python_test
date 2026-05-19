#set集合会自动去重，存储不重复的元素
#无序 不可重复 可修改
s1={"c","d","e","f","g"}
s2=set()
#空集合定义不可以用{}，{}表示的是空字典，由于集合石无序的，因此是不支持下标索引访问
# 方法                功能描述	                        示例
# add(..)	        添加元素到集合中	                s1.add('t')
# remove(..)	    移除集合中的指定元素                s1.remove('t')
#                  （指定元素不存在将报错）
# pop()	            随机删除集合中的元素并返回	        e = s1.pop()
# clear()	        清空集合	                        s1.clear()
# difference()	    求取两个集合的差集                 s1.difference(s2)
#         （包含在第一个集合但不包含在第二个集合的元素）
# union()	        求取两个集合的并集	                s1.union(s2)
# intersection()	求取两个集合的交集	                s1.intersection(s2)