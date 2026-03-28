import cv2
import mediapipe as mp
import numpy as np
import time

# --- Setup MediaPipe Tasks ---
BaseOptions = mp.tasks.BaseOptions
HandLandmarker = mp.tasks.vision.HandLandmarker
HandLandmarkerOptions = mp.tasks.vision.HandLandmarkerOptions
VisionRunningMode = mp.tasks.vision.RunningMode

# Global variables to store results and canvas state
latest_result = None
canvas = np.zeros((720, 1280, 3), np.uint8)
prev_x, prev_y = 0, 0
current_color = (0, 0, 255) # Red in BGR

def result_callback(result, output_image, timestamp_ms):
    global latest_result
    latest_result = result

# Initialize the Landmarker
options = HandLandmarkerOptions(
    base_options=BaseOptions(model_asset_path='hand_landmarker.task'),
    running_mode=VisionRunningMode.LIVE_STREAM,
    num_hands=1,
    result_callback=result_callback
)

cap = cv2.VideoCapture(2, cv2.CAP_DSHOW) 
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)

with HandLandmarker.create_from_options(options) as landmarker:
    while cap.isOpened():
        success, frame = cap.read()
        if not success: break

        frame = cv2.flip(frame, 1)
        # Convert to MediaPipe Image format
        mp_image = mp.Image(image_format=mp.ImageFormat.SRGB, data=cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
        
        # Send frame for async processing
        timestamp = int(time.time() * 1000)
        landmarker.detect_async(mp_image, timestamp)

        if latest_result and latest_result.hand_landmarks:
            # Get the first hand's landmarks
            hand_landmarks = latest_result.hand_landmarks[0]
            
            # Tips: Index (8) and Thumb (4)
            idx = hand_landmarks[8]
            thm = hand_landmarks[4]
            
            ix, iy = int(idx.x * 1280), int(idx.y * 720)
            tx, ty = int(thm.x * 1280), int(thm.y * 720)

            # Calculate Pinch Distance
            dist = np.sqrt((ix - tx)**2 + (iy - ty)**2)

            if dist < 50: # Pinch Threshold
                if prev_x != 0:
                    cv2.line(canvas, (prev_x, prev_y), (ix, iy), current_color, 8)
                prev_x, prev_y = ix, iy
                
                # Color Switching Logic (Upper zones)
                if iy < 100:
                    if ix < 200: current_color = (0, 0, 255) # Red
                    elif 200 < ix < 400: current_color = (255, 0, 0) # Blue
                    elif 1000 < ix < 1280: canvas[:] = 0 # Clear
            else:
                prev_x, prev_y = 0, 0

        # Merge Canvas with Frame
        img_gray = cv2.cvtColor(canvas, cv2.COLOR_BGR2GRAY)
        _, img_inv = cv2.threshold(img_gray, 20, 255, cv2.THRESH_BINARY_INV)
        img_inv = cv2.cvtColor(img_inv, cv2.COLOR_GRAY2BGR)
        frame = cv2.bitwise_and(frame, img_inv)
        frame = cv2.bitwise_or(frame, canvas)

        # UI Overlay
        cv2.rectangle(frame, (0, 0), (200, 100), (0, 0, 255), -1)
        cv2.rectangle(frame, (200, 0), (400, 100), (255, 0, 0), -1)
        cv2.putText(frame, "CLEAR", (1050, 60), cv2.FONT_HERSHEY_SIMPLEX, 1, (255, 255, 255), 2)

        cv2.imshow("Air Canvas Pro (3.13 Fix)", frame)
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

cap.release()
cv2.destroyAllWindows()