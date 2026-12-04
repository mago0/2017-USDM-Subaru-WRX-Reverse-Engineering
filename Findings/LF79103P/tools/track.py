import capstone,struct,re,sys,pickle,os
b=open(__import__('os').environ.get('ROM','2017_WRX_FA20DIT_6MTread_image.bin'),'rb').read()
md=capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_SH2A|capstone.CS_MODE_BIG_ENDIAN)
CODE=(0x1000,0x1F0000)
def u32(a): return struct.unpack('>I',b[a:a+4])[0]
def s20(v):
    v&=0xfffff
    return (v-(1<<20))&0xffffffff if v&0x80000 else v
def run(targets):
    targets=set(targets); out=[]
    a=CODE[0]; regs={}; gbr=None
    while a<CODE[1]:
        ok=False
        for ins in md.disasm(b[a:a+0x4000],a):
            ok=True; a=ins.address+ins.size
            if a>CODE[1]: break
            m=ins.mnemonic; o=ins.op_str
            ops=[x.strip() for x in re.split(r',(?![^()]*\))',o)] if o else []
            ea=None
            mm=re.match(r'@\((-?\d+),(r\d+|gbr)\)',ops[-1]) if ops else None
            if mm:
                base=gbr if mm.group(2)=='gbr' else regs.get(mm.group(2))
                if base is not None: ea=(base+int(mm.group(1)))&0xffffffff
            elif ops and re.fullmatch(r'@(r\d+)',ops[-1]):
                base=regs.get(ops[-1][1:]); ea=base
            # also source ea for loads
            sea=None
            if len(ops)>=2:
                ms=re.match(r'@\((-?\d+),(r\d+|gbr)\)',ops[0])
                if ms:
                    base=gbr if ms.group(2)=='gbr' else regs.get(ms.group(2))
                    if base is not None: sea=(base+int(ms.group(1)))&0xffffffff
                elif re.fullmatch(r'@(r\d+)\+?',ops[0]) : sea=regs.get(ops[0].strip('@+'))
            for e,kind in ((ea,'dst'),(sea,'src')):
                if e in targets: out.append((ins.address,kind,hex(e),m,o))
            # bit ops single operand form: bst.b #7,@(5,r6)
            # update regs
            if m=='movi20' or m=='movi20s':
                imm=int(ops[0].lstrip('#'));
                rn=ops[1]
                v=s20(imm) if m=='movi20' else (s20(imm>>8)<<8)&0xffffffff if False else None
                if m=='movi20s':
                    w1,w2=struct.unpack('>HH',b[ins.address:ins.address+4])
                    raw=(((w1>>4)&0xf)<<16)|w2
                    v=(s20(raw)<<8)&0xffffffff
                regs[rn]=v
            elif m=='mov.l' and len(ops)==2 and ops[0].startswith('0x'):
                regs[ops[1]]=u32(int(ops[0],16))
            elif m=='ldc' and ops[-1]=='gbr':
                gbr=regs.get(ops[0])
            elif m=='mov' and len(ops)==2 and ops[0].startswith('#'):
                regs[ops[1]]=int(ops[0][1:])&0xffffffff
            elif m=='mov' and len(ops)==2 and ops[0].startswith('r'):
                regs[ops[1]]=regs.get(ops[0])
            elif m=='add' and len(ops)==2 and ops[0].startswith('#') and regs.get(ops[1]) is not None:
                regs[ops[1]]=(regs[ops[1]]+int(ops[0][1:]))&0xffffffff
            elif m=='add' and len(ops)==2 and ops[0]=='r'+ops[0][1:] and regs.get(ops[1]) is not None and regs.get(ops[0]) is not None:
                regs[ops[1]]=(regs[ops[1]]+regs[ops[0]])&0xffffffff
            elif len(ops)>=1 and re.fullmatch(r'r\d+',ops[-1]) and not m.startswith(('cmp','tst','bld','bst','jsr','jmp')):
                regs.pop(ops[-1],None)
            if m in('rts','rts/n','rtv/n'): regs={}
        if not ok: a+=2
    return out
if __name__=='__main__':
    t=[int(x,16) for x in sys.argv[1:]]
    for r in run(t): print('%06x %s %s  %s %s'%r)
