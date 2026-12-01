import struct,sys
b=open(__import__('os').environ.get('ROM','2017_WRX_FA20DIT_6MTread_image.bin'),'rb').read()
def xrefs(t):
    res=[]
    p=struct.pack('>I',t);i=b.find(p)
    while i!=-1: res.append(('lit',i)); i=b.find(p,i+1)
    for i in range(0,len(b)-5,2):
        w1,w2,w3=struct.unpack('>HHH',b[i:i+6])
        if (w1&0xf00e)==0:
            imm=(((w1>>4)&0xf)<<16)|w2
            if imm&0x80000: imm-=1<<20
            if w1&1: imm<<=8
            if imm==t: res.append(('movi20',i))
            elif w1&1 and abs(t-imm)<128:
                # look for add #k,rn shortly after
                n=(w1>>8)&0xf
                for j in range(i+4,i+12,2):
                    w=struct.unpack('>H',b[j:j+2])[0]
                    if (w>>12)==7 and ((w>>8)&0xf)==n:
                        k=w&0xff; k=k-256 if k>127 else k
                        if imm+k==t: res.append(('movi20s+add',i))
                        break
        if (w1>>12)==0xB:
            d=w1&0xfff
            if d&0x800: d-=0x1000
            if i+4+d*2==t: res.append(('bsr',i))
    return res
if __name__=='__main__':
    for a in sys.argv[1:]: print(a,[(k,hex(i)) for k,i in xrefs(int(a,16))])
