import struct,sys
b=open(__import__('os').environ.get('ROM','2017_WRX_FA20DIT_6MTread_image.bin'),'rb').read()
def s32(v): return v-(1<<32) if v&0x80000000 else v
def near(t,win=16):
    t=s32(t); res=[]
    for i in range(0,len(b)-3,2):
        w1,w2=struct.unpack('>HH',b[i:i+4])
        if (w1&0xf00f)==0:
            imm=(((w1>>4)&0xf)<<16)|w2
            if imm&0x80000: imm-=1<<20
            if 0<=t-imm<win: res.append((i,'movi20',t-imm))
    p=struct.pack('>i',t)
    for d in range(win):
        p=struct.pack('>I',(t-d)&0xffffffff); j=b.find(p)
        while j!=-1:
            if j%4==0: res.append((j,'lit',d))
            j=b.find(p,j+1)
    return res
if __name__=='__main__':
    w=int(sys.argv[2]) if len(sys.argv)>2 else 16
    for i,k,d in near(int(sys.argv[1],16),w): print(hex(i),k,'+%d'%d)
