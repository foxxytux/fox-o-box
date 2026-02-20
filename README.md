# 🦊 Box O' Fox

**Box O' Fox** is a lightweight, rootless Linux container engine written in Python.

> **Note:** This project was written by **Gemini**, but improved upon by me.

---

## 🚀 Features

* **Zero-Dependency Setup:** Instantly deploys an Alpine Linux environment.
* **Rootless Isolation:** Utilizes `CLONE_NEWUSER`, `CLONE_NEWNS`, and `CLONE_NEWUTS` to provide a "Fake Root" environment without requiring sudo.
* **Network Isolation:** Supports a dedicated `ISOLATE` mode using `CLONE_NEWNET` to completely disconnect the container from the host network.
* **Persistent Shared Storage:** Maps a host directory (`fox_share`) to the container's `/mnt` directory using bind mounts.
* **Custom Root Paths:** Ability to specify a custom directory to act as the container's root via the `PATH` argument.
* **One-Shot Execution:** Supports passing direct commands as arguments to be executed within the isolated environment.
* **Smart World Builder:** Automatically detects existing rootfs to skip redundant downloads and extractions.

---

## 🛠️ Installation & Usage

### 1. Project Structure
Ensure the following files are in your workspace:
config.py, world_builder.py, engine.py, main.py

### 2. Interactive Shell (Default)
Launch the default Alpine environment:
$ python3 main.py

### 3. Custom Path Support
Deploy the container using a specific directory as the rootfs:
$ python3 main.py PATH /home/user/my_custom_box

### 4. Isolate Mode (No Network)
Create a sandbox with zero network access:
$ python3 main.py ISOLATE

### 5. Running Commands Directly
Execute a command and exit immediately:
$ python3 main.py "apk add python3 && python3 --version"
(also works with 3 and 4. example: "python3 main.py ISOLATE ls")

---

## 📂 Module Overview

* main.py: The entry point. Handles argument parsing logic for `PATH`, `ISOLATE`, and `RESET`.
* engine.py: The core engine. Manages namespace unsharing, ID mapping, mounting, and the `chroot` process.
* world_builder.py: Handles rootfs lifecycle (Downloading, Extracting, and Integrity Checks).
* config.py: Contains kernel flags, URLs, and default path configurations.
