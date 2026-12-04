/* Ghidra 12.2 SuperH:BE:32:SH-2A decompilation via REA fork, FUN_000d1924 @ 0xd1924 */

/* WARNING: Removing unreachable block (ram,0x000d1b48) */
/* WARNING: Removing unreachable block (ram,0x000d1b00) */
/* WARNING: Removing unreachable block (ram,0x000d1aca) */
/* WARNING: Removing unreachable block (ram,0x000d1a12) */
/* WARNING: Removing unreachable block (ram,0x000d1986) */
/* WARNING: Removing unreachable block (ram,0x000d1962) */

void FUN_000d1924(undefined2 param_1,undefined2 param_2,char param_3,char param_4,char param_5,
                 char param_6,char param_7,char param_8,char param_9,undefined1 *param_10,
                 char *param_11,char *param_12)

{
  bool bVar1;
  short *psVar2;
  char cVar3;
  int iVar4;
  short sVar5;
  char cVar6;
  ushort uVar7;
  short sVar9;
  char cVar10;
  int iVar8;
  
  cVar6 = '\x7f';
  if ((*DAT_000d1b60 < 0x1fc1) && (cVar6 = -0x80, -0x1fc2 < *DAT_000d1b60)) {
    cVar6 = (char)(*DAT_000d1b60 >> 6);
  }
  cVar10 = '\x7f';
  if ((*DAT_000d1b60 < 0x1fc1) && (cVar10 = -0x80, -0x1fc2 < *DAT_000d1b60)) {
    cVar10 = (char)(*DAT_000d1b60 >> 6);
  }
  bVar1 = true;
  if ((param_8 != '\0') && ((param_8 == '\0' || (param_9 != '\0')))) {
    bVar1 = false;
  }
  if (bVar1) {
    if (param_3 == '\0') {
      if (param_4 == '\0') {
        cVar3 = (*(code *)PTR_FUN_000d1b64)(&DAT_00065ba0);
      }
      else {
        cVar3 = (*(code *)PTR_FUN_000d1b64)(&DAT_00065bb4);
      }
    }
    else if (param_4 == '\0') {
      cVar3 = (*(code *)PTR_FUN_000d1b64)(&DAT_00065b78);
    }
    else {
      cVar3 = (*(code *)PTR_FUN_000d1b64)(&DAT_00065b8c);
    }
  }
  else if (param_4 == '\0') {
    cVar3 = (*(code *)PTR_FUN_000d1b64)(&DAT_00065bc8,param_2,param_1);
  }
  else {
    cVar3 = (*(code *)PTR_FUN_000d1b64)(&DAT_00065bdc);
  }
  *param_11 = cVar3;
  uVar7 = (short)cVar3 - (short)cVar6;
  sVar5 = (short)((int)cVar3 << 6);
  if ((short)uVar7 < 0) {
    uVar7 = -uVar7;
    if ((short)uVar7 < 0) {
      uVar7 = 0;
    }
  }
  else if ((short)uVar7 < 0) {
    uVar7 = 0;
  }
  if ((int)cVar3 < (int)cVar10) {
    iVar4 = (int)*DAT_000d1b60 - (uint)*(ushort *)(PTR_DAT_000d1b68 + 2);
    if (iVar4 < -0x8000) {
      iVar4 = -0x8000;
    }
    sVar9 = (short)iVar4;
    if (sVar9 < sVar5) goto LAB_000d1a78;
  }
  else {
    iVar4 = (int)*DAT_000d1b60 + (uint)*(ushort *)PTR_DAT_000d1b68;
    if (0x7fff < iVar4) {
      iVar4 = 0x7fff;
    }
    sVar9 = (short)iVar4;
    if (sVar5 < sVar9) {
LAB_000d1a78:
      sVar9 = sVar5;
    }
  }
  if ((param_4 == *(char *)((int)DAT_000d1b60 + 3)) && (*(char *)(DAT_000d1b60 + 1) == param_3)) {
    DAT_fff8428c = *(char *)(DAT_000d1b60 + 2);
  }
  else {
    DAT_fff8428c = '\x01';
  }
  if ((uVar7 & 0xff) <= (ushort)(byte)PTR_DAT_000d1b68[4]) {
    DAT_fff8428c = '\0';
  }
  if (DAT_fff8428c == '\0') {
    sVar9 = sVar5;
  }
  cVar6 = (char)(sVar9 >> 6);
  if (bVar1) {
    cVar10 = '\x7f';
    if ((sVar9 < 0x1fc1) && (cVar10 = -0x80, -0x1fc2 < sVar9)) {
      cVar10 = cVar6;
    }
    iVar8 = (int)(short)((short)cVar10 + (short)param_5 + (short)param_6);
    if (iVar8 < 0x80) {
      iVar4 = -0x80;
      if (-0x81 < iVar8) {
        iVar4 = iVar8;
      }
      goto LAB_000d1b26;
    }
  }
  else {
    cVar10 = '\x7f';
    if ((sVar9 < 0x1fc1) && (cVar10 = -0x80, -0x1fc2 < sVar9)) {
      cVar10 = cVar6;
    }
    sVar5 = (short)cVar10 + (short)param_6 + (short)param_7;
    if (sVar5 < 0x80) {
      iVar4 = (int)(char)sVar5;
      if (sVar5 < -0x80) {
        iVar4 = -0x80;
      }
      goto LAB_000d1b26;
    }
  }
  iVar4 = 0x7f;
LAB_000d1b26:
  *param_10 = (char)iVar4;
  cVar10 = '\x7f';
  if ((sVar9 < 0x1fc1) && (cVar10 = -0x80, -0x1fc2 < sVar9)) {
    cVar10 = cVar6;
  }
  *param_12 = cVar10;
  psVar2 = DAT_000d1b60;
  *(char *)((int)DAT_000d1b60 + 3) = param_4;
  *psVar2 = sVar9;
  *(char *)(psVar2 + 1) = param_3;
  return;
}

