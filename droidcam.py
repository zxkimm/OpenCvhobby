import cv2

DROIDCAM_INDEX = 1                               # 0 = laptop webcam, 1 = DroidCam (from your test)
DROIDCAM_URL = "http://192.168.1.5:4747/video"   # IP:port shown in the phone app
USE_URL = False                                  # True = use the Wi-Fi URL instead

if USE_URL:
    cap = cv2.VideoCapture(DROIDCAM_URL)
else:
    cap = cv2.VideoCapture(DROIDCAM_INDEX, cv2.CAP_MSMF)

if not cap.isOpened():
    print("Cannot open DroidCam. Is the client running and Start pressed?")
    raise SystemExit

while True:
    ret, frame = cap.read()
    if not ret:
        print("Failed to grab frame")
        break

    cv2.imshow("DroidCam", frame)

    if cv2.waitKey(1) & 0xFF == ord("q"):
        break

cap.release()
cv2.destroyAllWindows()