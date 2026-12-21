# NetProwler-ESP v1.1

This is a hardware project I made building with MicroPython and an ESP32-S3.

## What it does

NetProwler-ESP is a portable, hardware-based 2.4 GHz Wi-Fi network scanner and telemetry tool running on the ESP32-S3-N8R2. Built with a focus on portability, physical hardware feedback, and seamless serial streaming to both desktop and mobile devices.

## Features

- **2.4 GHz Wireless Scanning**: Sweeps nearby access points directly using the ESP32-S3's built-in Wi-Fi radio
- **On-Demand Hardware Trigger**: Uses the physical onboard `BOOT` button (`GPIO 0`) to start fresh scans without resetting the USB connection
- **RGB LED Status Radar**: Uses the onboard NeoPixel (`GPIO 48`) to show live hardware states (Cyan while scanning, Red if no networks are found, Solid Green during output, and Blinking Green when complete)
- **MAC Address Formatting**: Isolates raw 6-byte BSSID hardware addresses and formats them into readable colon-separated hex
- **Security Protocol Decoding**: Maps raw Wi-Fi authentication codes into human-readable security descriptions (OPEN, WEP, WPA-PSK, WPA2-PSK, WPA2-ENT, WPA3-PSK, OWE, and more)
- **Hidden Network Detection**: Automatically catches empty SSID broadcasts and labels them as `Hidden Network`
- **SerialFlow Ready**: Streams clean, formatted telemetry lines over USB Serial (`115200` baud) to both Windows terminals and mobile apps like SerialFlow
- **Standalone Execution**: Can be flashed as `main.py` to run independently off a phone, power bank, or wall adapter
- **Shows Many Properties**: Strength, channels, security, name, MAC address.

## Hardware Controls & LED States

| Control / Color | Action / State |
|-----------------|----------------|
| `BOOT` Button (`GPIO 0`) | Trigger a new Wi-Fi scan |
| `RST` Button | Hard reset the ESP32-S3 board |
| **Cyan LED** | Actively scanning 2.4 GHz Wi-Fi channels |
| **Solid Green LED** | Networks found and streaming over serial |
| **Red LED** | No networks detected |
| **Blinking Green LED** | Scan and serial output complete |
| **Purple LED**| Secure networks detected|
|**Orange LED**| Open networks detected|
|**White LED**| Weak signal detected|

## How to run

Make sure you have MicroPython flashed onto your ESP32-S3 and `mpremote` installed on your PC:

```bash
pip install esptool
pip install mpremote
```

To run the script live over USB:

```bash
python -m mpremote connect COM4 run blink.py
```

To save it permanently onto the ESP32-S3 so it runs automatically on power-up (for SerialFlow on mobile):

```bash
python -m mpremote connect COM4 cp blink.py :main.py
```

## Made with

MicroPython, ESP32-S3-N8R2, `network`, `machine`, `neopixel`, `mpremote`, SerialFlow

## What I learned

- Flashing MicroPython firmware onto an ESP32-S3 using `esptool`
- Controlling physical GPIO pins and pull-up inputs (`Pin(0, Pin.IN, Pin.PULL_UP)`)
- Driving addressable NeoPixel RGB LEDs (`GPIO 48`) for hardware state feedback
- Using the `network` module in Station mode (`STA_IF`) to perform raw wireless scans
- Unpacking raw byte tuples returned by hardware radios
- Converting raw binary bytes into hexadecimal MAC addresses using `.hex(":")`
- Mapping integer authentication flags to readable security protocols
- Streaming live serial data over USB (`115200` baud) to PC terminals and mobile serial monitors

## Improvements from earlier versions

- Upgraded from a basic RGB color-cycling test script to a full 2.4 GHz Wi-Fi scanner
- Added physical `BOOT` button (`GPIO 0`) polling so scans run on demand without dropping the USB serial connection
- Added visual NeoPixel status indicators for scanning, success, empty results, and completion
- Replaced raw tuple dumps with clean, formatted strings displaying Network Name, MAC Address, and Security Type
- Added fallback handling for hidden networks and unknown authentication codes
- Wrapped the scanner in a continuous loop so unlimited scans can be triggered per session
- Added channel and signal strength viewing and a cleaner viewing format 

## Future Improvements

- Color-code the onboard RGB LED based on the strongest nearby signal.
- Wireless Bluetooth Low Energy (BLE) UART streaming to SerialFlow without a USB cable.
- Summary of the whole scan like: 20 networks detected; 10 networks with excellent signal, 5 with good, 2 with fair signal and 3 with bad signal.
- Show if public or not.
- Colour code output text based on signal strength.
