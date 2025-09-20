#!/usr/bin/env python3
import socket
import struct
import sys

def wake_on_lan(mac_address, broadcast_ip='255.255.255.255', port=9):
    """
    Send a Wake-on-LAN magic packet to wake up a computer.

    Args:
        mac_address: MAC address in format 'XX-XX-XX-XX-XX-XX' or 'XX:XX:XX:XX:XX:XX'
        broadcast_ip: Broadcast IP address (default: 255.255.255.255)
        port: Port number (default: 9, can also use 7)
    """
    # Remove separators and convert to uppercase
    mac_address = mac_address.replace('-', '').replace(':', '').upper()

    # Validate MAC address format
    if len(mac_address) != 12:
        raise ValueError("MAC address must be 12 hex digits")

    # Convert MAC address to bytes
    mac_bytes = bytes.fromhex(mac_address)

    # Create magic packet: 6 bytes of FF + 16 repetitions of MAC address
    magic_packet = b'\xFF' * 6 + mac_bytes * 16

    print(f"Magic packet size: {len(magic_packet)} bytes")
    print(f"Magic packet (hex): {magic_packet.hex()[:32]}...")

    # Send the magic packet via UDP broadcast
    with socket.socket(socket.AF_INET, socket.SOCK_DGRAM) as sock:
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        try:
            bytes_sent = sock.sendto(magic_packet, (broadcast_ip, port))
            print(f"[SUCCESS] Wake-on-LAN packet sent successfully!")
            print(f"   Target: {mac_address}")
            print(f"   Broadcast: {broadcast_ip}:{port}")
            print(f"   Bytes sent: {bytes_sent}")
            return True
        except Exception as e:
            print(f"[FAILED] Failed to send WoL packet: {e}")
            return False

def test_multiple_targets(mac_address):
    """Test WoL packet to multiple broadcast addresses"""
    targets = [
        ("255.255.255.255", 9),   # Global broadcast
        ("255.255.255.255", 7),   # Global broadcast (alt port)
        ("192.168.1.255", 9),     # Local subnet broadcast (adjust for your network)
        ("192.168.1.255", 7),     # Local subnet broadcast (alt port)
        ("192.168.1.100", 9),     # Direct IP (replace with target PC IP)
    ]

    results = []
    for ip, port in targets:
        print(f"\n--- Testing {ip}:{port} ---")
        success = wake_on_lan(mac_address, ip, port)
        results.append((ip, port, success))

    print("\n=== RESULTS ===")
    for ip, port, success in results:
        status = "[SUCCESS]" if success else "[FAILED]"
        print(f"{ip}:{port} - {status}")

if __name__ == "__main__":
    # Replace with your target PC's MAC address
    # You can find it with: ipconfig /all (Windows) or ifconfig (Linux/Mac)
    PC_MAC = "XX-XX-XX-XX-XX-XX"  # Replace with actual MAC address

    print("=== Wake-on-LAN Test Script ===")
    print(f"Target MAC: {PC_MAC}")
    print(f"Python version: {sys.version}")

    if PC_MAC == "XX-XX-XX-XX-XX-XX":
        print("\n[ERROR] Please update the PC_MAC variable with your target PC's MAC address!")
        print("Find your MAC address with:")
        print("  Windows: ipconfig /all")
        print("  Linux/Mac: ifconfig")
        sys.exit(1)

    if len(sys.argv) > 1 and sys.argv[1] == "--test-all":
        test_multiple_targets(PC_MAC)
    else:
        print(f"\n--- Single Test (192.168.1.255:9) ---")
        wake_on_lan(PC_MAC, "192.168.1.255", 9)
        print("\nTo test all targets, run: python wake_pc.py --test-all")