#  Smart Classroom — Power Saving System

**SmartEye PowerSave** — an on-prem, privacy-first system that automatically turns off lights and fans when a classroom is empty.  
Combines lightweight computer vision for occupancy detection with low-cost IoT (ESP32 + relay). Built for fast deployment in educational institutions.

---

##  One-line
Automatically detect room occupancy and control lights/fans to reduce energy waste — secure, local, and easy to install.

---

##  Key Features
-  Camera-based occupancy detection (background subtraction)  
-  Local, real-time control via ESP32 (MQTT / Wi-Fi)  
-  Falls back to motion sensor (PIR) if desired  
-  Privacy-first: no raw video uploading; can run entirely on local LAN  
-  Lightweight: works on a laptop, Raspberry Pi, or mini-PC

---

##  Why this matters
Many campuses waste electricity because lights/fans remain ON in empty classrooms. This project reduces wasted energy, improves sustainability, and delivers a quick ROI.

**Estimated saving (example):**  
- 6 fans × 50W + 4 tube lights × 10W = **340 W** per classroom.  
- If wasted 1 hour daily → **0.34 kWh/day** → 300 classrooms → **102 kWh/day** → ~**₹2.2 lakh/year** (at ₹6/unit).

---

##  Block diagram (high level)


- Camera or PIR determines occupancy.
- Detector publishes `occupied` / `empty` to MQTT topic.
- ESP32 subscribes, toggles relay accordingly.

---

##  Components (Hardware)
| Item | Purpose | Approx Cost (INR) |
|------|---------|--------------------|
| USB webcam or IP camera (1080p) | Occupancy / face feed | ₹800–3500 |
| ESP32 dev board | IoT controller (Wi-Fi + MQTT) | ₹600–1200 |
| Relay module (1–4 ch) | Switch AC loads (via electrician) | ₹250–700 |
| 5V DC power supply | Power ESP32 and relay | ₹300–700 |
| PIR motion sensor (optional) | Redundant occupancy detection | ₹150 |

> **Safety**: For mains wiring, always use a certified electrician and opto-isolated relay modules or contactors.

---

##  Software stack
- Python 3.10+  
- OpenCV (occupancy detection: MOG2 background subtraction)  
- paho-mqtt (MQTT client)  
- (Optional) Mosquitto broker for MQTT (local)

---

##  Quick start — hardware + software (demo)
1. Setup MQTT broker (local machine or Raspberry Pi). Example: Mosquitto.
2. Upload `esp32_relay_mqtt.ino` to your ESP32 and configure Wi-Fi + MQTT credentials.
3. Place camera to view classroom area. (Prefer wide-angle slightly above entrance.)
4. On your laptop or Pi, create a virtualenv and install Python deps:
```bash
python -m venv venv
source venv/bin/activate   # Windows: .\venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
