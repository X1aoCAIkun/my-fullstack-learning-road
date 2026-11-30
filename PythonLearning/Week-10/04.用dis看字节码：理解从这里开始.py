# Python中有dis模块用于看代码的字节码（CPython可以看懂）

import dis


def add(a: int, b: int) -> int:
    return a + b

dis.dis(add)
"""
  6           0 RESUME                   0
  7           2 LOAD_FAST                0 (a)
              4 LOAD_FAST                1 (b)
              6 BINARY_OP                0 (+)
             10 RETURN_VALUE

RESUME: 函数的开始(3.11+引入)
LOAD_FAST: 把局部变量压入栈顶
BINARY_OP 0 (+): 弹出两个值、相加、压回栈
RETURN_VALUE: 弹出栈顶作为返回值
CALL: 调用函数
STORE_FAST: 把栈顶存到局部变量
LOAD_GLOBAL: 加载全局变量(比LOAD_FAST慢)
左边左部分的数字是源码行号
左边右部分的数字是字节偏移量
左边的数字是操作数, 括号里的是dis的注释, 不是字节码里的东西
"""
# 划重点：CPython是栈式虚拟机————所有运算都在一个“操作数栈”上做：压栈、
# 弹栈、运算、压栈。这就是为什么LOAD_FAST比LOAD_GLOBAL快————前者直接
# 数组下标、后者要查dict

# 练习：看下面三段代码的字节码，比较谁更快
def f1() -> list[int]:
    return [x*2 for x in range(10)]

def f2() -> list[int]:
    result = []
    for x in range(10):
        result.append(x*2)
    return result

dis.dis(f1)
dis.dis(f2)
# f1用的是LIST_APPEND(专门优化的字节码)，f2用LOAD_METHOD + CALL
# (匹配后调用函数)。f1显著更快，f2还要先LOAD_METHOD(3.12+被合并进LOAD_ATTR)
# 根据索引去找方法,再调用，这就是为什么列表推导式比for循环快30%