# Talkpod A36 Calibration Tool

Cross-platform calibration tool for the Talkpod A36 radio. Reverse-engineered from the original Windows-only JJCCA37 software.

## Quick Start

Open `index.html` in a web browser. That's it.

## Serial Communication

### Option 1: Chrome / Edge (recommended)

Use Chrome or Edge — the Web Serial API lets you read/write the radio directly from the browser. Click **Port** to select your radio's serial port.

### Option 2: Python Bridge (any browser)

For Firefox, Safari, or other browsers, run the serial bridge:

```
pip install pyserial websockets
python serial_bridge.py
```

The bridge runs on `ws://localhost:8765`. Open `index.html` and it connects automatically.

## Usage

1. **Connect** your radio via USB programming cable
2. Click **Port** to select the serial port
3. Click **Read Radio** to download calibration from the radio
4. Edit values across the tabs:
   - **High Power / Low Power** — TX power per band (0–255)
   - **SQL (UHF) / SQL (VHF)** — Squelch tables
   - **Settings** — Frequency ranges, battery ADC, modulation, noise
5. Click **Write Radio** to upload calibration to the radio
6. Use **Save** / **Open** to save/load calibration as JSON files

## Keyboard Shortcuts

- `Ctrl+N` — New (reset to defaults)
- `Ctrl+O` — Open file
- `Ctrl+S` — Save file

## File Format

Calibration files use JSON format (`.json`). The legacy `.dat` format from the original Windows software is not supported — read from the radio to create your first file.
