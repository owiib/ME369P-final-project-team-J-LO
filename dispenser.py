import time
import cv2
import serial


PORT = "COM9"
BAUD = 9600
CAMERA_INDEX = 1
FLOWRATE_OZ_PER_S = 20 / 18.95
HEADROOM_OZ = 2
VALID_SIZES = {12, 16, 20, 24, 32, 50}
CONFIRM_FRAMES = 10
CLEAR_FRAMES = 60


def fill_ms(cup_oz):
    """Pump on-time in milliseconds for a given cup size."""
    target_oz = max(cup_oz - HEADROOM_OZ, 0)
    return int(target_oz / FLOWRATE_OZ_PER_S * 1000)

def wait_for_done(ser, timeout_s):
    """Wait for the Arduino to report the fill is finished."""
    end = time.time() + timeout_s
    while time.time() < end:
        line = ser.readline().decode(errors="ignore").strip()
        if line:
            print("Arduino:", line)
        if line == "done":
            return True
    return False

def main():
    ser = serial.Serial(PORT, BAUD, timeout=0.5)
    time.sleep(2)                      # Arduino resets when the port opens
    ser.reset_input_buffer()

    cap = cv2.VideoCapture(CAMERA_INDEX)
    detector = cv2.QRCodeDetectorAruco()

    last_code, streak, missing = None, 0, 0
    armed = True                       # True = ready to fill the next cup
    status = "Waiting for cup"

    while True:
        ok, frame = cap.read()
        if not ok:
            continue

        try:
            data, _, _ = detector.detectAndDecode(frame)
        except cv2.error:
            data = ""
        code = data.strip() or None

        # Track how steadily a code is seen / how long it has been gone
        if code:
            missing = 0
            streak = streak + 1 if code == last_code else 1
            last_code = code
        else:
            streak = 0
            missing += 1
            if missing >= CLEAR_FRAMES and not armed:
                armed = True
                status = "Waiting for cup"

        # Fill once per cup
        if armed and code and streak >= CONFIRM_FRAMES:
            size = int(code) if code.isdigit() else None
            if size in VALID_SIZES:
                # wait for user to situate their bottle after scanning
                print('Cup found! Dispensing in 3')
                time.sleep(1) 
                print('2')
                time.sleep(1)
                print('1')
                time.sleep(1)
                print()

                ms = fill_ms(size)
                print(f"Cup {size} oz -> pump on for {ms} ms")
                ser.reset_input_buffer()
                ser.write(f"{ms}\n".encode())
                ok = wait_for_done(ser, ms / 1000 + 3)
                status = f"Filled {size} oz - remove cup" if ok else "No reply from Arduino!"
            else:
                status = f"Unknown code: {code}"
            armed = False              # don't refill until the cup is removed

        cv2.putText(frame, status, (10, 30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)
        cv2.imshow("Cup filler", frame)
        if cv2.waitKey(1) & 0xFF == ord("q"):
            break


    cap.release()
    cv2.destroyAllWindows()
    ser.close()


if __name__ == "__main__":
    main()
