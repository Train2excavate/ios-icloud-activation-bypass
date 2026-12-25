#!/usr/bin/env python3
import os
import sys
import time
import signal
import asyncio  # <-- 1. Add this import
import paramiko
from scp import SCPClient
from pymobiledevice3.usbmux import select_devices_by_connection_type, create_mux

# <-- 2. Add 'async' and 'await' here
async def get_device():
    devices = await select_devices_by_connection_type(connection_type='USB')
    if not devices:
        print("[✗] No iOS device found")
        sys.exit(1)
    device = devices[0]
    print(f"[✓] Found device: {device.serial}")
    return device

# (transfer_file and execute_command stay normal 'def' since paramiko/SCP are synchronous)

# <-- 3. Make run_bypass and main 'async def' and 'await' async calls
async def run_bypass(device):
    print("\n[*] Starting activation bypass...")
    mux = await create_mux()
    sock = await mux.connect(device, 44)
    transport = paramiko.Transport(sock)
    # ... rest of your existing run_bypass code ...

async def main():
    signal.signal(signal.SIGINT, lambda s, f: sys.exit(0))
    signal.signal(signal.SIGTERM, lambda s, f: sys.exit(0))
    print("iOS Activation Bypass Tool")
    print("=" * 50)
    device = await get_device()
    local_file = os.path.join(os.getcwd(), "mobileactivationd")
    remote_file = "/var/root/mobileactivationd"
    if not transfer_file(device, local_file, remote_file):
        sys.exit(1)
    await run_bypass(device)

if __name__ == "__main__":
    asyncio.run(main())  # <-- 4. Start the asyncio event loop here
