import network # Scanner
import neopixel # LED
from machine import Pin # Buttons
import time  # Delay

AUTH_MODES = { # Wi-Fi security types
    0: "OPEN (No password)",
    1: "WEP (Outdated/weak)",
    2: "WPA-PSK (Old personal)",
    3: "WPA2-PSK (Standard home)",
    4: "WPA/WPA2 (Mixed personal)",
    5: "WPA2-ENT (School/work login)",
    6: "WPA3-PSK (Modern personal)",
    7: "WPA2/WPA3 (Mixed modern)",
    8: "WAPI-PSK (China standard)",
    9: "OWE (Encrypted open)",
}

WIFI_CHANNELS = { # Wi-Fi channels with frequency and overlap info
    1: "Ch 1 (2.412 GHz - Clean/Non-overlapping)",
    2: "Ch 2 (2.417 GHz - Overlaps Ch 1 & 6)",
    3: "Ch 3 (2.422 GHz - Overlaps Ch 1 & 6)",
    4: "Ch 4 (2.427 GHz - Overlaps Ch 1 & 6)",
    5: "Ch 5 (2.432 GHz - Overlaps Ch 1 & 6)",
    6: "Ch 6 (2.437 GHz - Clean/Non-overlapping)",
    7: "Ch 7 (2.442 GHz - Overlaps Ch 6 & 11)",
    8: "Ch 8 (2.447 GHz - Overlaps Ch 6 & 11)",
    9: "Ch 9 (2.452 GHz - Overlaps Ch 6 & 11)",
    10: "Ch 10 (2.457 GHz - Overlaps Ch 6 & 11)",
    11: "Ch 11 (2.462 GHz - Clean/Non-overlapping)",
    12: "Ch 12 (2.467 GHz - UK/EU extra channel)",
    13: "Ch 13 (2.472 GHz - UK/EU extra channel)",
    14: "Ch 14 (2.484 GHz - Japan only)",
}


boot_btn = Pin(0, Pin.IN, Pin.PULL_UP) # Button to trigger scan

wlan = network.WLAN(network.STA_IF) # Wi-Fi interface
wlan.active(True) # Enable Wi-Fi

print("Ready! Press the BOOT button on the ESP32-S3 to scan Wi-Fi...")

def get_signal_label(rssi):
    if rssi >= -65:
        return f"{rssi} dBm (Excellent)"
    elif rssi >= -78:
        return f"{rssi} dBm (Good)"
    elif rssi >= -87:
        return f"{rssi} dBm (Fair)"
    else:
        return f"{rssi} dBm (Weak)"



while True:
    scanning = True

    while scanning:
        if boot_btn.value() == 0: # If button is pressed
            print("Initiating nearby networks scan...\n")
            time.sleep(0.5)
        else:
            continue
        np = neopixel.NeoPixel(Pin(48), 1) # Enable led
        np[0] = (0, 255, 255) # Cyan
        np.write() # Show cyan
        networks = wlan.scan() # Scan for networks
        networks = wlan.scan()
        networks.sort(key=lambda x: x[3], reverse=True)
        scanning = False # Stop scanning


    if not networks: # If no networks found
        np[0] = (255, 0, 0) # Red
        np.write() # Show red
        time.sleep(3)
        np[0] = (0, 0, 0) # Off
        np.write() # Turn off
        continue # Go back to scanning

    for net in networks:
        np[0] = (0, 255, 0) # Green
        np.write() # Show green
        print("NETWORK NAME: " + (net[0].decode("utf-8") or "Hidden Network") + "    " +  "MAC: " + net[1].hex(":") + "    " + "Security: " + AUTH_MODES.get(net[4], f"OTHER({net[4]})") + "    " +  "CHANNEL:" + WIFI_CHANNELS.get(net[2], f"Ch {net[2]} (Unknown)") + "    " + get_signal_label(net[3]) + "\n") # Print network info

    time.sleep(1)

    readycols = [(0, 0, 0), (0, 255, 0)]

    print(f"Total networks: {len(networks)}")

    open_count = 0
    for net in networks:
        if net[4] == 0 or net[4] == 9:
            open_count += 1
    print(f"Open networks: {open_count}")

    weak_count = 0
    for net in networks:
        if net[4] == 1:
            weak_count += 1
    print(f"Weak networks: {weak_count}")

    secure_count = len(networks) - open_count - weak_count
    print(f"Secure networks: {secure_count}")

    print("Scan complete. Press BOOT button again to scan again.")

    for item in range(3):
        for col in readycols: # Blink green and off
            np[0] = col
            np.write()
            time.sleep(0.5)

    end_cols = []

    if open_count > 0:
        end_cols.append((255, 102, 0))  # Orange for open networks

    if weak_count > 0:
        end_cols.append((255, 255, 255))  # White for weak networks

    if secure_count > 0:
        end_cols.append((128, 0, 128))  # Purple for secure networks

    for i in range(3):  
        for col in end_cols:
            np[0] = col
            np.write()
            time.sleep(1)

    np[0] = (0, 0, 0) # Off
    np.write() # Turn off
