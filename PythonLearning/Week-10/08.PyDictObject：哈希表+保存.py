# 之前学习了list的底层源码，其实还是比较好理解的；
# 而Object/dictobject.c是CPython最复杂、最优雅的代码之一。

"""
回顾一下解决哈希冲突的方法：
在Java HashMap中采用链地址法（每个槽都是一个链表）；
但在Python中采用的是开放寻址（撞了就找下一个空位）；
而CPython采用的方法是后者，它用伪随机探测（perturb变量），让冲突分布更均匀
"""

"""
PEP 468：dict保持插入顺序：
Python3.7+ dict默认有序。秘密在于两层结构：
struct _dictkeysobject{
    Py_ssize dk_size;          // 哈希索引表
    Py_ssize dk_indices[];    // 紧凑索引:[0, 1, 2, ...]
    PyDictKeyEntry dk_entries[];    // 真正的（key, hash, value）数组，按插入顺序
}
"""
# 这里举个类比：
# 图书馆 = 书架 + 目录卡片
# dk_entries = 书架（按入库时间摆放）
# dk_indices = 卡片（按字母索引指向书架位置）
# 在冲突时只动卡片，不动书架，所以插入顺序保持

# 性能关键：hash函数
print(hash("abc"))      # 整数
print(hash((1, 2, 3)))      # tuple 可哈希
# print(hash([1, 2]))         # 报错：list 不可哈希
"""
注意了：可变对象是不可以哈希的————因为内容一改，hash就变了，
dict就找不回来了。这就是为什么list等可变对象不可以当key
"""

# 练习：解释一下代码为什么出bug
key = [1, 2, 3]
d = {tuple(key): "v"}
key.append(4)
print(d.get(tuple(key)))            # None
# 原因在于：tuple(key)第一次是(1, 2, 3)，第二次是(1, 2, 3, 4)
# hash不同，自然找不到。dict的key存进去那一刻就被“拍照”了，
# 后续改了key就是一个新key了，而d中没有对应key的值，所以输出None