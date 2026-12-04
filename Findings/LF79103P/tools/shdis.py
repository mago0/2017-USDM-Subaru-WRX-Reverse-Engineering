import capstone,sys,struct
b=open(__import__('os').environ.get('ROM','2017_WRX_FA20DIT_6MTread_image.bin'),'rb').read()
md=capstone.Cs(capstone.CS_ARCH_SH, capstone.CS_MODE_SH2A|capstone.CS_MODE_BIG_ENDIAN)
def dis(start,end):
    a=start
    while a<end:
        got=False
        for ins in md.disasm(b[a:end],a):
            got=True
            extra=''
            if ins.mnemonic.startswith('mov.l') and '@(' in ins.op_str and 'pc' in ins.op_str:
                disp=(struct.unpack('>H',b[ins.address:ins.address+2])[0]&0xff)*4
                la=((ins.address+4)&~3)+disp
                extra='  ; =%#x'%struct.unpack('>I',b[la:la+4])[0]
            if ins.mnemonic.startswith('mov.w') and '@(' in ins.op_str and 'pc' in ins.op_str:
                disp=(struct.unpack('>H',b[ins.address:ins.address+2])[0]&0xff)*2
                la=ins.address+4+disp
                extra='  ; =%#x'%struct.unpack('>H',b[la:la+2])[0]
            print('%06x: %-10s %s%s'%(ins.address,ins.mnemonic,ins.op_str,extra))
            a=ins.address+ins.size
        if a<end:
            print('%06x: .word %04x'%(a,struct.unpack('>H',b[a:a+2])[0])); a+=2
if __name__=='__main__':
    dis(int(sys.argv[1],16),int(sys.argv[2],16))
