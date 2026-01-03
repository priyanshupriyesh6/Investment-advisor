# Mobile app (Expo)

This is a minimal Expo React Native client that calls the Flask backend `/plan` endpoint.

Instructions:

1. Install Node.js (LTS) and npm.
2. Install Expo CLI (optional):

```bash
npm install -g expo-cli
```

3. From `mobile_app` folder:

```bash
cd mobile_app
npm install
npx expo start
```

4. Scan the QR code with the Expo Go app on your phone (Android/iOS). If your PC's LAN IP is not `10.176.147.14`, update `API_BASE` at the top of `App.js` to your PC's IP (for example `http://192.168.1.42:5000`).

Notes:
- The Flask backend must be running and reachable from your phone (same Wi‑Fi). Use the machine's LAN IP.
- This is a simple demo; for production use add authentication, input validation, secure transport (HTTPS), and better UI.
