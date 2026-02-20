import os

ROOTFS_URL = "https://dl-cdn.alpinelinux.org/alpine/v3.19/releases/x86_64/alpine-minirootfs-3.19.1-x86_64.tar.gz"
ROOTFS_DIR = os.path.expanduser("~/fox_world")
HOST_SHARE = os.path.expanduser("~/fox_share")

CLONE_NEWUSER = 0x10000000
CLONE_NEWNS   = 0x00020000
CLONE_NEWUTS  = 0x04000000
CLONE_NEWNET = 0x40000000
