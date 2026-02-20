import os
import shutil
import urllib.request
import subprocess
from config import ROOTFS_URL, ROOTFS_DIR, HOST_SHARE

def bootstrap(force=False):
    os.makedirs(HOST_SHARE, exist_ok=True)
    
    abs_rootfs = os.path.abspath(ROOTFS_DIR)
    # bin/sh yerine busybox ana binary'sine bakalım, çünkü sh bazen symlink hatasına düşer
    target_bin = os.path.join(abs_rootfs, "bin/busybox")
    
    # Debug için klasöre gerçekten bakalım
    print(f"🔍 [Check] Checking for binary: {target_bin}")

    if not force and os.path.exists(target_bin):
        print("✅ [Builder] World detected, skipping download.")
        return
    
    print("❌ [Builder] World incomplete! Rebuilding...")

    if os.path.exists(abs_rootfs):
        shutil.rmtree(abs_rootfs)
    os.makedirs(abs_rootfs)

    tar_path = os.path.join(abs_rootfs, "alpine.tar.gz")
    print(f"📥 [Builder] Downloading Alpine...")
    urllib.request.urlretrieve(ROOTFS_URL, tar_path)
    
    print("🏗️  [Builder] Extracting...")
    try:
        # --no-same-owner: Dosyaları senin kullanıcınla açar
        # --no-overwrite-dir: Mevcut klasör yetkilerini bozmaz
        subprocess.run([
            "tar", 
            "--no-same-owner", 
            "--no-same-permissions",
            "-xpf", tar_path, 
            "-C", abs_rootfs
        ], check=True)
        
        # Tar dosyasını hemen silme, eğer başarılı olduysa sil
        if os.path.exists(os.path.join(abs_rootfs, "bin/busybox")):
            os.remove(tar_path)
            print("✅ [Builder] Success!")
        else:
            print("⚠️ [Builder] Extraction finished but busybox is missing!")
            
    except Exception as e:
        print(f"❌ [Builder] Tar error: {e}")

    # DNS Fix
    etc_dir = os.path.join(abs_rootfs, "etc")
    os.makedirs(etc_dir, exist_ok=True)
    with open(os.path.join(etc_dir, "resolv.conf"), "w") as f:
        f.write("nameserver 8.8.8.8\n")
