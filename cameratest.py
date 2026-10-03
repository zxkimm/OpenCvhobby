import cv2
for i in range(5):
    cap = cv2.VideoCapture(i, cv2.CAP_MSMF)   # or cv2.CAP_DSHOW, whichever worked for you
    ok, frame = cap.read()
    print(i, cap.isOpened(), ok)
    if ok:
        cv2.imshow(f"camera {i}", frame)
    cap.release()
cv2.waitKey(0)
cv2.destroyAllWindows()