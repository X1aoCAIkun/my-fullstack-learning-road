# 对于CPython，每个数据对象都有一个专门的字段记录其自身以及引用数

# 引力计数（主力）
"""
每个PyObject都有 ob_refcnt 字段：
typedef struct _object{
    Py_ssize_t ob_refcnt;      // 引用计数
    PyTypeObject *ob_type      // 数据类型
}
"""

import sys

a: list = []
print(sys.getrefcount(a))     # 2 (a 自己+getrefcount临时引用)
b = a
print(sys.getrefcount(a))     # 3
del b
print(sys.getrefcount(a))       # 2
# 注意：原则是当一个数据对象的refcnt=0时立刻释放它及引用对象的内存空间

# 分代GC（处理循环引用）
c: list = []
d: list = []
c.append(d)
d.append(c)      # c和d相互引用，refcnt永远>=1
del c, d        # 只删掉名字，其实还互相指着对放，refcnt 降不到0， 永远不释放？
# 其实不是的，GC模块定期扫描，找到这种循环垃圾回收掉。
# gc会将循环链内部的引用临时减1
# 分三代（gen 0/1/2），新对象在gen 0，活下来的升gen
import gc

print(gc.get_count())           # (gen0_count, gen1, gen2)
gc.collect()                # 手动触发