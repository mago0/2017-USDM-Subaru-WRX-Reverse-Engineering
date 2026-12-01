#!/usr/bin/env python3
"""Empirical memory map: classify every 4-aligned 32-bit big-endian word by target range.
Usage: ROM=rom.bin python3 memmap.py   (defaults to 2017_WRX_FA20DIT_6MTread_image.bin)"""
import struct,os,collections
b=open(os.environ.get('ROM','2017_WRX_FA20DIT_6MTread_image.bin'),'rb').read();N=len(b)
ram=collections.Counter();per=collections.Counter();rom=0
for a in range(0,N-3,4):
    v=struct.unpack('>I',b[a:a+4])[0]
    if v in (0,0xffffffff): continue
    if 0xFFF80000<=v<0xFFFA0000: ram[v&0xFFFFF000]+=1
    elif 0xFFFE0000<=v<=0xFFFFFFFF: per[v&0xFFFFF000]+=1
    elif v<N: rom+=1
print("ROM pointers into image:",rom)
print("RAM refs:",sum(ram.values()),"range %08x-%08x"%(min(ram),max(ram)+0xfff))
for k in sorted(ram,key=lambda x:-ram[x])[:12]: print("  RAM %08x %d"%(k,ram[k]))
print("Peripheral pages:")
for k in sorted(per,key=lambda x:-per[x])[:15]: print("  PER %08x %d"%(k,per[k]))
