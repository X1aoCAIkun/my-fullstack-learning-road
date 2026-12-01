# Python是一门动态语言，通常在确定了一个list后，其容量也就是元素的个数，但是后续依然可以在容量满时append元素。
"""list的扩容：元素塞满了底层数组、不够放新元素时，去内存新开一块更大的连续空间，
把旧数据全部拷贝过去，再释放旧空间，斌且多预留空位，避免每次append都扩容。"""
# 但是list的这种扩容是1.125倍的扩，原因依然再CPython中：
# 在 Objects/listobject.c 的 list_resize：
# new_allocated = ((size_t)newsize + (newsize >> 3) + 6) & ~(size_t)3;
# 将这句C语言翻译成Python就是：
# new_allocated = (newsize + newsize // 8 + 6) & ~3      # ~3 = 对齐到 4 的倍数
"""展开说：每次扩容= newsize * 1.125 + 6，再向上对齐到4的倍数
至于为什么 +6，是因为当起始list容量很小时，扩1.125几乎没变，所以+6"""
"""
当前长度	扩容后空间
0 → 1	   4
4 → 5	   8
8 → 9	   16
16 → 17	   24
32 → 33	   40
需要注意的是，这个1.125是缓慢靠近的，在小数组时这个扩容倍数还是很大的，所以这个表格只是表现趋势是向1.125靠近。
"""
# 对比其他语言：Java ArrayList是1.5倍，C++ vector是2倍。
# 而Python选1.125是“省内存优先”————大量小列表依然很浪费空间
"""均摊复杂度：虽然单次扩容是 O(n)（要 memcpy），
但每个元素被 copy 的总次数有上界，均摊到每次 append 仍是 O(1)。"""

# 实际测试
import sys  

lst: list = []
prev = sys.getsizeof(lst)
for i in range(40):
    lst.append(i)
    cur = sys.getsizeof(lst)
    if cur != prev:
        print(f"len={len(lst)}, size={cur} bytes")
        prev = cur
# 可以看到是趋近于1.125的