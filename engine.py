import os
import subprocess
import ctypes
from config import ROOTFS_DIR, HOST_SHARE, CLONE_NEWUSER, CLONE_NEWNS, CLONE_NEWUTS, CLONE_NEWNET

libc = ctypes.CDLL('libc.so.6')

def enter_ghost_world(arg, arg2, arg3=HOST_SHARE):
    real_uid, real_gid = os.getuid(), os.getgid()

    if arg == "ISOLATE":
        if libc.unshare(CLONE_NEWUSER | CLONE_NEWNS | CLONE_NEWUTS | CLONE_NEWNET) != 0:
            raise RuntimeError("❌ Kernel/Network isolation failed.")        
    else:     
        if libc.unshare(CLONE_NEWUSER | CLONE_NEWNS | CLONE_NEWUTS) != 0:
            raise RuntimeError("❌ Kernel isolation failed.")        

    with open("/proc/self/uid_map", "w") as f: f.write(f"0 {real_uid} 1")
    with open("/proc/self/setgroups", "w") as f: f.write("deny")
    with open("/proc/self/gid_map", "w") as f: f.write(f"0 {real_gid} 1")

    if arg != "ISOLATE":
        container_mnt = os.path.join(ROOTFS_DIR, "mnt")
        os.makedirs(container_mnt, exist_ok=True)
        subprocess.run(["mount", "--bind", arg3, container_mnt], check=True)
    
    os.chdir(ROOTFS_DIR)
    os.chroot(".")
    os.chdir("/")

    os.environ["PATH"] = "/usr/sbin:/usr/bin:/sbin:/bin"
    os.environ["PS1"] = r"🦊 [Box-o-Fox] \w # "
    libc.sethostname(b"fox-box", 7)

    print(f"🚀 Ghost World Active.")
    if arg2=="":
        subprocess.run(["/bin/sh"], env=os.environ)
    else:
        subprocess.run(["/bin/sh", "-c", arg2], env=os.environ)
    
