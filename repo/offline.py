import ctypes as c,errno,runpy,sys,socket
s=c.CDLL('libseccomp.so.2')
s.seccomp_init.restype=c.c_void_p
ctx=c.c_void_p(s.seccomp_init(0x7fff0000))
if not ctx: raise RuntimeError('seccomp_init')
for name in (b'socket',b'connect',b'socketpair',b'io_uring_setup'):
    n=s.seccomp_syscall_resolve_name(name)
    if n<0 or s.seccomp_rule_add(ctx,0x50000|errno.EPERM,n,0):
        raise RuntimeError(name)
if s.seccomp_load(ctx): raise RuntimeError('seccomp_load')
try: socket.socket()
except PermissionError: print('socket: EPERM',file=sys.stderr)
else: raise RuntimeError('network guard failed')
