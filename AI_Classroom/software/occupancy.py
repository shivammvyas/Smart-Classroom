#!/usr/bin/env python3
"""
occupancy_detector.py
Simple occupancy detector using background subtraction (MOG2).
Publishes occupancy ("occupied"/"empty") to an MQTT topic.
"""

import cv2
import json
import time
import argparse
import paho.mqtt.client as mqtt

def load_config(path):
    with open(path, 'r') as f:
        return json.load(f)

def main(config):
    cap_src = config.get("camera_source", 0)
    mqtt_cfg = config["mqtt"]
    topic = mqtt_cfg.get("topic", "smartclassroom/room101/occupancy")
    broker = mqtt_cfg.get("broker", "127.0.0.1")
    port = mqtt_cfg.get("port", 1883)
    threshold_area = config.get("min_contour_area", 2000)
    empty_timeout = config.get("empty_timeout_seconds", 60)  # declare empty after this many seconds

    client = mqtt.Client()
    if mqtt_cfg.get("username"):
        client.username_pw_set(mqtt_cfg["username"], mqtt_cfg.get("password"))
    client.connect(broker, port, 60)
    client.loop_start()

    cap = cv2.VideoCapture(cap_src)
    if not cap.isOpened():
        print("Camera not opened. Exiting.")
        return

    backSub = cv2.createBackgroundSubtractorMOG2(history=500, varThreshold=50, detectShadows=True)

    last_state = None
    last_motion_time = time.time()

    try:
        while True:
            ret, frame = cap.read()
            if not ret:
                time.sleep(0.1)
                continue

            # resize for speed
            frame_small = cv2.resize(frame, (640, 360))
            fgMask = backSub.apply(frame_small)
            _, thresh = cv2.threshold(fgMask, 244, 255, cv2.THRESH_BINARY)
            contours, _ = cv2.findContours(thresh, cv2.RETR_EXTERNAL, cv2.CHAIN_APPROX_SIMPLE)

            motion_detected = False
            for c in contours:
                if cv2.contourArea(c) > threshold_area:
                    motion_detected = True
                    # draw rectangle (optional)
                    (x, y, w, h) = cv2.boundingRect(c)
                    cv2.rectangle(frame_small, (x, y), (x + w, y + h), (0, 255, 0), 2)

            now = time.time()
            if motion_detected:
                last_motion_time = now
                state = "occupied"
            else:
                if (now - last_motion_time) >= empty_timeout:
                    state = "empty"
                else:
                    state = "occupied"  # keep previous state until timeout

            if state != last_state:
                print(f"State change: {state} at {time.strftime('%Y-%m-%d %H:%M:%S')}")
                client.publish(topic, state, qos=1, retain=True)
                last_state = state

            # Optional: show frame (comment out on headless)
            cv2.imshow("Occupancy", frame_small)
            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print("Stopping...")

    cap.release()
    cv2.destroyAllWindows()
    client.loop_stop()
    client.disconnect()

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--config", "-c", default="mqtt_config.json", help="Path to config JSON")
    args = parser.parse_args()
    cfg = load_config(args.config)
    main(cfg)
