#!/usr/bin/env python3
"""
Talkpod A36 Calibration Tool - Serial Bridge

WebSocket server that exposes serial port access for browsers that
don't support the Web Serial API (Firefox, Safari).

Usage:
    pip install pyserial websockets
    python serial_bridge.py

The bridge listens on ws://localhost:8765.
"""

import asyncio
import json
import serial
import serial.tools.list_ports
import websockets

ser = None


async def handle_message(websocket):
    async for raw in websocket:
        global ser
        try:
            msg = json.loads(raw)
            cmd = msg.get("cmd", "")

            if cmd == "list_ports":
                ports = [p.device for p in serial.tools.list_ports.comports()]
                await websocket.send(json.dumps({"ok": True, "ports": ports}))

            elif cmd == "open":
                if ser and ser.is_open:
                    ser.close()
                ser = serial.Serial(
                    port=msg["port"],
                    baudrate=msg.get("baud", 57600),
                    bytesize=serial.EIGHTBITS,
                    parity=serial.PARITY_NONE,
                    stopbits=serial.STOPBITS_ONE,
                    timeout=1,
                    write_timeout=1,
                )
                ser.read_buffer_size = 1024
                ser.write_buffer_size = 1024
                await websocket.send(json.dumps({"ok": True}))

            elif cmd == "write":
                if not ser or not ser.is_open:
                    await websocket.send(json.dumps({"ok": False, "error": "Port not open"}))
                    continue
                ser.write(bytes(msg["data"]))
                await websocket.send(json.dumps({"ok": True}))

            elif cmd == "read":
                if not ser or not ser.is_open:
                    await websocket.send(json.dumps({"ok": False, "error": "Port not open"}))
                    continue
                count = msg["count"]
                timeout = msg.get("timeout", 1.0)
                ser.timeout = timeout
                data = ser.read(count)
                if len(data) < count:
                    await websocket.send(json.dumps({
                        "ok": False,
                        "error": f"Timeout: got {len(data)}/{count} bytes"
                    }))
                else:
                    await websocket.send(json.dumps({
                        "ok": True,
                        "data": list(data)
                    }))

            elif cmd == "close":
                if ser and ser.is_open:
                    ser.close()
                ser = None
                await websocket.send(json.dumps({"ok": True}))

            else:
                await websocket.send(json.dumps({"ok": False, "error": f"Unknown command: {cmd}"}))

        except Exception as e:
            await websocket.send(json.dumps({"ok": False, "error": str(e)}))


async def main():
    print("Talkpod A36 Serial Bridge")
    print("Listening on ws://localhost:8765")
    print("Press Ctrl+C to stop")
    async with websockets.serve(handle_message, "localhost", 8765):
        await asyncio.Future()


if __name__ == "__main__":
    asyncio.run(main())
