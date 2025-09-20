# Wake-on-LAN Python Script

A simple Python script to send Wake-on-LAN (WoL) magic packets to wake up computers remotely over the network.

## Features

- Send WoL packets to wake up remote computers
- Support for both broadcast and direct IP targeting
- Multiple port testing (ports 7 and 9)
- Validates MAC address format
- Cross-platform compatibility (Windows, Linux, macOS)

## Requirements

- Python 3.x
- Network access to target computer
- Target computer must have Wake-on-LAN enabled in BIOS/UEFI and network adapter settings

## Usage

1. Find your target computer's MAC address:
   - **Windows**: `ipconfig /all`
   - **Linux/macOS**: `ifconfig`

2. Edit the script and replace `XX-XX-XX-XX-XX-XX` with your target's MAC address

3. Run the script:
   ```bash
   python wake_pc.py
   ```

4. Test multiple targets and ports:
   ```bash
   python wake_pc.py --test-all
   ```

## Configuration

Update these variables in the script:
- `PC_MAC`: Replace with your target computer's MAC address
- Network addresses in `test_multiple_targets()` to match your network setup

## How it Works

The script creates a "magic packet" containing:
- 6 bytes of `0xFF`
- 16 repetitions of the target MAC address

This packet is sent via UDP broadcast to wake up the target computer.

## License

MIT License - Feel free to use and modify as needed.