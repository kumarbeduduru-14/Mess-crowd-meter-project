# Mess & Canteen Crowd Meter

A beginner-friendly Flask mini project. It provides:
- QR-based demo check-in and check-out links
- Live occupied and available seat count
- Automatic dashboard refresh every 5 seconds
- Simple time-based rush prediction

## Run in VS Code (Windows)

1. Install Python 3.10+.
2. Open this folder in Visual Studio Code.
3. Open Terminal > New Terminal.
4. Create a virtual environment:
   `py -m venv venv`
5. Activate it:
   `venv\Scripts\activate`
6. Install packages:
   `pip install -r requirements.txt`
7. Run:
   `python app.py`
8. Open `http://127.0.0.1:5000` in your browser.

Click **Show QR Codes** to view the demo QR codes.

## Important demo notes
- Change `TOTAL_SEATS = 60` in app.py to your canteen capacity.
- This is a classroom prototype, not a production attendance system.
- The QR codes use the sample visitor name `Guest`. For multiple students, create individual QR links such as `/checkin?name=Student1` and `/checkout?name=Student1`.
- `127.0.0.1` works only on the same computer. For phone scanning, run Flask with `app.run(host="0.0.0.0", debug=True)` and use your computer's local Wi-Fi IP in the QR URL. Both devices must be on the same network.
- Data is stored locally in `crowd_data.json`. Delete that file to reset the demo.
- Rush prediction is a simple time-rule estimate, not AI or a learned forecast.
