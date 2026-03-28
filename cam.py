import cv2
cap = cv2.VideoCapture(2, cv2.CAP_DSHOW) 
while True:
    ret, frame = cap.read()
    if not ret: 
        print("Still no feed. Try changing index to 1 or 2.")
        break
    cv2.imshow("Test", frame)
    if cv2.waitKey(1) & 0xFF == ord('q'): break
cap.release()
cv2.destroyAllWindows()