import os
import json
import socket
import subprocess

def get_android_device_info():
    """Hàm tự động lấy thông tin phần cứng thật từ Termux"""
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip_address = s.getsockname()[0]
        s.close()
    except Exception:
        ip_address = "127.0.0.1"

    try:
        device_model = subprocess.check_output("getprop ro.product.model", shell=True).decode('utf-8').strip()
        android_version = subprocess.check_output("getprop ro.build.version.release", shell=True).decode('utf-8').strip()
    except Exception:
        device_model = "LG V50 ThinQ"
        android_version = "11"

    if not device_model:
        device_model = "Unknown Android Device"

    device_data = {
        "device_name": device_model,
        "android_version": f"Android {android_version}",
        "ip_address": ip_address,
        "status": "Online",
        "role": "Worker-Node"
    }
    return device_data

def save_device_to_library():
    info = get_android_device_info()
    clean_name = info['device_name'].lower().replace(' ', '_').replace('(', '').replace(')', '')
    filename = f"devices/{clean_name}.json"
    
    os.makedirs('devices', exist_ok=True)
    
    with open(filename, 'w', encoding='utf-8') as f:
        json.dump(info, f, ensure_ascii=False, indent=4)
        
    print("\n==================================================")
    print(f"🎉 ĐÃ KHỞI TẠO BỆNH ÁN THIẾT BỊ THÀNH CÔNG!")
    print(f"📱 Thiết bị: {info['device_name']} ({info['android_version']})")
    print(f"🌐 IP mạng LAN: {info['ip_address']}")
    print(f"📂 File lưu tại: {filename}")
    print("==================================================\n")

if __name__ == "__main__":
    save_device_to_library()
