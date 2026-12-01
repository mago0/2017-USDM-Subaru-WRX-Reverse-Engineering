/* Ghidra 12.2 SuperH:BE:32:SH-2A decompilation via REA fork, entry @ 0xe8 */

void entry(undefined4 param_1,undefined4 param_2,undefined4 param_3)

{
  int iVar1;
  undefined2 *puVar2;
  undefined1 uVar3;
  
  *DAT_000001fc = *DAT_000001fc & 0x7f;
  *DAT_00000200 = DAT_000001e0;
  *DAT_00000204 = DAT_000001e2;
  *DAT_00000208 = DAT_000001e4;
  *DAT_0000020c = DAT_000001e6;
  *DAT_00000210 = DAT_000001e6;
  *DAT_00000214 = DAT_000001e8;
  *DAT_00000218 = DAT_000001ea;
  *DAT_0000021c = DAT_000001ec;
  *DAT_00000220 = DAT_000001ee;
  *DAT_00000224 = DAT_000001f0;
  *DAT_00000228 = DAT_000001e6;
  uVar3 = 0;
  if (((*DAT_0000022c & 0x20) == 0) && (((uint)(int)*DAT_00000200 >> 8 & 8) == 0)) {
    uVar3 = 0xa5;
  }
  *DAT_00000230 = uVar3;
  (*DAT_00000234)(0xf0,param_2,param_3,0);
  (*DAT_00000238)();
  (*DAT_0000023c)();
  iVar1 = DAT_00000240;
  (*DAT_00000244)();
  (*DAT_00000248)();
  *DAT_0000024c = DAT_000001f2;
  *DAT_00000250 = DAT_000001f4;
  *DAT_0000024c = DAT_000001f6;
  puVar2 = DAT_0000024c;
  *DAT_00000254 = (ushort)DAT_00000258 & *DAT_00000254;
  *DAT_0000025c = PTR_DAT_000001f8._0_2_;
  *DAT_00000260 = 3;
  *DAT_00000254 = (ushort)DAT_00000264 | *DAT_00000254;
  *(undefined2 **)(iVar1 + -4) = puVar2;
  (*DAT_00000268)();
  return;
}

