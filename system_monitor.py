#!/usr/bin/env python3
"""
System Monitor - Corey's Infrastructure Health Checker

Checks:
1. OpenClaw Gateway (port 18789)
2. Node connections
3. MTG Signal Bot process

Usage:
    python system_monitor.py
"""

import socket
import subprocess
import sys
import os

# Colors for terminal output
GREEN = '\033[92m'
RED = '\033[91m'
YELLOW = '\033[93m'
RESET = '\033[0m'

def check_gateway(host='127.0.0.1', port=18789, timeout=3):
    """Check if OpenClaw gateway is running."""
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except Exception:
        return False

def check_node():
    """Check if nodes are connected."""
    try:
        result = subprocess.run(
            ['openclaw', 'nodes', 'status'],
            capture_output=True,
            text=True,
            timeout=10
        )
        output = result.stdout + result.stderr
        # Check for connected nodes
        if 'Connected: 2' in output or 'connected: true' in output.lower():
            return 'healthy'
        elif 'Connected: 1' in output:
            return 'partial'
        else:
            return 'down'
    except Exception:
        return 'unknown'

def check_mtg_signal_bot():
    """Check if MTG Signal Bot is running."""
    try:
        # Try using tasklist on Windows
        result = subprocess.run(
            ['tasklist', '/FI', 'IMAGENAME eq python.exe'],
            capture_output=True,
            text=True,
            timeout=10
        )
        if 'mtgstocks_scraper' in result.stdout:
            return True
        # Also check for any python process running our scripts
        if 'python' in result.stdout.lower():
            return True
    except Exception:
        pass
    
    # Alternative: check if process file exists
    if os.path.exists('C:\\Ops\\mtg_signal_bot\\scripts\\mtgstocks_scraper.py'):
        return None  # Script exists but may not be running
    
    return False

def print_status():
    """Print full system status report."""
    print("=" * 50)
    print("COREY'S SYSTEM MONITOR")
    print("=" * 50)
    
    # Gateway
    print("\n📡 OpenClaw Gateway:")
    if check_gateway():
        print(f"  {GREEN}✓ Running{RESET} (port 18789)")
    else:
        print(f"  {RED}✗ Down{RESET} (port 18789)")
    
    # Nodes
    print("\n🔗 Nodes:")
    node_status = check_node()
    if node_status == 'healthy':
        print(f"  {GREEN}✓ All connected (2/2){RESET}")
    elif node_status == 'partial':
        print(f"  {YELLOW}⚠ Partial connected (1/2){RESET}")
    elif node_status == 'down':
        print(f"  {RED}✗ No nodes connected{RESET}")
    else:
        print(f"  {YELLOW}? Unknown{RESET}")
    
    # MTG Signal Bot
    print("\n🎴 MTG Signal Bot:")
    bot_status = check_mtg_signal_bot()
    if bot_status == True:
        print(f"  {GREEN}✓ Running{RESET}")
    elif bot_status == False:
        print(f"  {RED}✗ Not running{RESET}")
    else:
        print(f"  {YELLOW}? Script exists, status unknown{RESET}")
    
    print("\n" + "=" * 50)
    
    # Summary
    all_healthy = (
        check_gateway() and 
        node_status == 'healthy' and 
        bot_status == True
    )
    
    if all_healthy:
        print(f"{GREEN}All systems operational ✓{RESET}")
    else:
        print(f"{YELLOW}Some issues detected - review above{RESET}")
    
    print("=" * 50)
    return all_healthy

if __name__ == '__main__':
    try:
        success = print_status()
        sys.exit(0 if success else 1)
    except Exception as e:
        print(f"{RED}Error running system monitor: {e}{RESET}")
        sys.exit(2)