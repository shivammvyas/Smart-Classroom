# Hardware readme

1. Connect ESP32 to Wi-Fi and MQTT server.
2. Relay wiring:
   - Use a relay module with opto-isolation.
   - Relay COM connects to Live (mains) through electrician.
   - Relay NO connects to lamp Live pin.
   - Neutral remains direct.
3. Power:
   - ESP32 powered by 5V/1A adapter
   - Relay Vcc by same 5V if supported
4. Safety:
   - Use proper insulation and enclosures.
   - Get a licensed electrician for mains wiring.
