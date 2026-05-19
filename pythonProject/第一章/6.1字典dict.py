#存储键值对（key：value）类型数据，可以根据键（key）找到对应的值（value)
# key不可重复(如果重复，后面的值会覆盖前面的值) 可以修改
#字典没有下标，和set一样
# 字典名称={key:value,key:value...}
# 字典名称={}
# 字典名称=dict()
#根据key获取value
# 值 = 字典名称[key]
# 字典（dict）中的value可以是任何类型的数据，而key不能为可变类型（如：不能为list、set、dict）
dict1={"王林":670,"李沐丸":608,"徐立国":580,"韩立":688}
print(dict1)
print(dict1["王林"])
dict1["王林"]=900
print(dict1)


# 添加	字典名称 [key] = value	往指定字典中添加 key-value 键值对	dict1 ["涛哥"] = 688

# 删除	字典名称.pop (key)	删除字典中指定的 key，并返回该 key 对应的 value	score = dict1.pop ("涛哥")
# 删除	del 字典名称 [key]	删除字典中指定的键值对	del dict1 ["涛哥"]

# 修改	字典名称 [key] = value	修改字典中指定的 key 对应的值	dict1 ["小智"] = 658

# 查询	字典名称 [key]	根据 key 获取 value	dict1 ["涛哥"]
# 查询	字典名称.get (key)	根据 key 获取 value	dict1.get ("涛哥")
# 查询	字典名称.keys ()	获取所有的 key	dict1.keys()
# 查询	字典名称.values ()	获取所有的 value	dict1.values()
# 查询	字典名称.items ()	获取所有的 key-value 键值对	dict1.items()
print(dict1.keys())
print(dict1.values())
print(dict1.items())