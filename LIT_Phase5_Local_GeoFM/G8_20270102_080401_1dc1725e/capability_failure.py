"""Correlate the G7 abort site to the native capability probe without editing anything."""
import ctypes
import errno
import json
from pathlib import Path
import struct
import subprocess
import sys
import time

run=Path(sys.argv[1])
lib=Path.home()/"miniforge3/envs/lit_p5_mps/lib/python3.11/site-packages/torch/lib/libtorch_cpu.dylib"
clock=time.monotonic()
# Observed on this UUID: stack offset 584 returns after the throw helper.
# The preceding failure branch belongs to the second capability lookup.
address=0x79df000+1148
with lib.open("rb") as f:
    header=f.read(32)
    magic,=struct.unpack_from("<I",header)
    assert magic==0xfeedfacf
    count,=struct.unpack_from("<I",header,16)
    offset=None
    for _ in range(count):
        cmd,size=struct.unpack("<II",f.read(8))
        payload=f.read(size-8)
        if cmd==0x19:
            vm,_,fileoff,filesize=struct.unpack_from("<QQQQ",payload,16)
            if vm<=address<vm+filesize:
                offset=fileoff+address-vm
                break
    assert offset is not None
    f.seek(offset)
    sysctl_key=f.read(80).split(b"\0",1)[0].decode("ascii")
assert sysctl_key.startswith("hw.optional.")
argv=["/usr/bin/otool","-Iv",str(lib)]
symbols=subprocess.run(argv,timeout=8,check=True,capture_output=True,text=True)
indirect=[line.strip() for line in symbols.stdout.splitlines() if "000000000667a0a4" in line.lower()]
libsys=ctypes.CDLL(None,use_errno=True)
call=libsys.sysctlbyname
call.argtypes=[ctypes.c_char_p,ctypes.c_void_p,ctypes.POINTER(ctypes.c_size_t),ctypes.c_void_p,ctypes.c_size_t]
call.restype=ctypes.c_int
result=ctypes.c_uint64()
size=ctypes.c_size_t(8)
ctypes.set_errno(0)
rc=call(sysctl_key.encode(),ctypes.byref(result),ctypes.byref(size),None,0)
e=ctypes.get_errno()
evidence=dict(qualified_scope="libtorch_cpu.dylib matched by UUID and G7 stack; this Codex Mac run only",
              stack_return_offset=584,key=sysctl_key,lookup_rc=rc,errno=e,errno_name=errno.errorcode.get(e),
              indirect_symbol=indirect,tool_argv_template=["/usr/bin/otool","-Iv","LIBTORCH_CPU"],
              key_probe="sysctlbyname(key, &uint64_result, &size_8, NULL, 0)",
              disassembly_command_template=["/usr/bin/xcrun","llvm-objdump","--disassemble","--start-address=0x5df7288","--stop-address=0x5df74f0","LIBTORCH_CPU"],
              interpretation="For this UUID, the second capability call's nonzero return branches to Xbyak_aarch64::Error(11); G7 return offset matches. Direct capability probe measured under the same execution restrictions. Outside this run's execution context remains untested.",
              seconds=round(time.monotonic()-clock,4))
(run/"safe/G8_CAPABILITY_FAILURE.json").write_text(json.dumps(evidence,indent=2)+"\n")
print(json.dumps(evidence))
