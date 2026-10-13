import cv2
import mediapipe as mp
import math
import serial
import time


# ============================================================
# ESP32 SETTINGS
# ============================================================

ESP32_PORT = "COM20"      
BAUD_RATE = 115200

esp32 = serial.Serial(
    ESP32_PORT,
    BAUD_RATE,
    timeout=1
)

time.sleep(2)

print("ESP32 connected!")


# ============================================================
# MEDIAPIPE
# ============================================================

mp_face_mesh = mp.solutions.face_mesh
mp_drawing = mp.solutions.drawing_utils

face_mesh = mp_face_mesh.FaceMesh(
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)


# ============================================================
# EYE LANDMARKS
# ============================================================

LEFT_EYE = [362, 385, 387, 263, 373, 380]
RIGHT_EYE = [33, 160, 158, 133, 153, 144]


# ============================================================
# EAR CALCULATION
# ============================================================

def calculate_ear(landmarks, eye_points, width, height):

    points = []

    for index in eye_points:

        x = int(landmarks[index].x * width)
        y = int(landmarks[index].y * height)

        points.append((x, y))

    vertical_1 = math.dist(points[1], points[5])
    vertical_2 = math.dist(points[2], points[4])

    horizontal = math.dist(points[0], points[3])

    ear = (vertical_1 + vertical_2) / (2.0 * horizontal)

    return ear


# ============================================================
# WEBCAM
# ============================================================

cap = cv2.VideoCapture(0)

if not cap.isOpened():

    print("ERROR: Could not open webcam.")

    esp32.close()

    exit()


print("AI Eye Detection Started!")
print("Close eyes for 3 seconds to activate buzzer.")
print("Press ESC to exit.")


# ============================================================
# SETTINGS
# ============================================================

EAR_THRESHOLD = 0.22

CLOSED_TIME = 3.0

eyes_closed_start = None

buzzer_on = False


# ============================================================
# MAIN LOOP
# ============================================================

while True:

    ret, frame = cap.read()

    if not ret:
        break


    # Mirror camera
    frame = cv2.flip(frame, 1)

    height, width, _ = frame.shape


    # BGR → RGB
    rgb_frame = cv2.cvtColor(
        frame,
        cv2.COLOR_BGR2RGB
    )


    # MediaPipe
    results = face_mesh.process(rgb_frame)


    eye_state = "NO FACE"
    average_ear = 0


    # ========================================================
    # FACE DETECTED
    # ========================================================

    if results.multi_face_landmarks:

        face_landmarks = results.multi_face_landmarks[0]

        landmarks = face_landmarks.landmark


        # Calculate EAR

        left_ear = calculate_ear(
            landmarks,
            LEFT_EYE,
            width,
            height
        )

        right_ear = calculate_ear(
            landmarks,
            RIGHT_EYE,
            width,
            height
        )


        average_ear = (
            left_ear + right_ear
        ) / 2


        # ====================================================
        # DETECT EYES
        # ====================================================

        if average_ear < EAR_THRESHOLD:

            eye_state = "EYES CLOSED"

        else:

            eye_state = "EYES OPEN"


        # ====================================================
        # EYES CLOSED
        # ====================================================

        if eye_state == "EYES CLOSED":

            # Start timer
            if eyes_closed_start is None:

                eyes_closed_start = time.time()


            # Calculate closed duration
            closed_duration = (
                time.time() - eyes_closed_start
            )


            # Check 3 seconds
            if closed_duration >= CLOSED_TIME:

                if not buzzer_on:

                    esp32.write(b"CLOSED\n")

                    print("3 SECONDS CLOSED → BUZZER ON")

                    buzzer_on = True


        # ====================================================
        # EYES OPEN
        # ====================================================

        elif eye_state == "EYES OPEN":

            # Reset timer
            eyes_closed_start = None


            # Turn buzzer OFF
            if buzzer_on:

                esp32.write(b"OPEN\n")

                print("EYES OPEN → BUZZER OFF")

                buzzer_on = False


        # ====================================================
        # DRAW FACE MESH
        # ====================================================

        mp_drawing.draw_landmarks(
            frame,
            face_landmarks,
            mp_face_mesh.FACEMESH_TESSELATION
        )


        # Draw eye points

        for index in LEFT_EYE + RIGHT_EYE:

            x = int(
                landmarks[index].x * width
            )

            y = int(
                landmarks[index].y * height
            )

            cv2.circle(
                frame,
                (x, y),
                3,
                (0, 255, 0),
                -1
            )


    else:

        # If face disappears, reset timer
        eyes_closed_start = None


        # Turn buzzer off
        if buzzer_on:

            esp32.write(b"OPEN\n")

            print("FACE LOST → BUZZER OFF")

            buzzer_on = False


    # ========================================================
    # CLOSED TIMER
    # ========================================================

    closed_duration = 0

    if eyes_closed_start is not None:

        closed_duration = (
            time.time() - eyes_closed_start
        )


    # ========================================================
    # DISPLAY EAR
    # ========================================================

    cv2.putText(
        frame,
        f"EAR: {average_ear:.2f}",
        (20, 40),
        cv2.FONT_HERSHEY_SIMPLEX,
        0.8,
        (255, 255, 255),
        2
    )


    # ========================================================
    # DISPLAY EYE STATE
    # ========================================================

    if eye_state == "EYES OPEN":

        cv2.putText(
            frame,
            "EYES OPEN",
            (20, 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (0, 255, 0),
            3
        )


    elif eye_state == "EYES CLOSED":

        cv2.putText(
            frame,
            "EYES CLOSED",
            (20, 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (0, 0, 255),
            3
        )


        # Show timer

        cv2.putText(
            frame,
            f"CLOSED: {closed_duration:.1f} / 3.0 sec",
            (20, 125),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.7,
            (0, 255, 255),
            2
        )


    else:

        cv2.putText(
            frame,
            "NO FACE",
            (20, 85),
            cv2.FONT_HERSHEY_SIMPLEX,
            1.0,
            (0, 255, 255),
            3
        )


    # ========================================================
    # BUZZER STATUS
    # ========================================================

    if buzzer_on:

        cv2.putText(
            frame,
            "ALARM: BUZZER ON",
            (20, 165),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 0, 255),
            3
        )

    else:

        cv2.putText(
            frame,
            "ALARM: OFF",
            (20, 165),
            cv2.FONT_HERSHEY_SIMPLEX,
            0.8,
            (0, 255, 0),
            2
        )


    # ========================================================
    # SHOW CAMERA
    # ========================================================

    cv2.imshow(
        "AI Eye Alert System",
        frame
    )


    # ESC
    if cv2.waitKey(1) & 0xFF == 27:

        break


# ============================================================
# CLEANUP
# ============================================================

cap.release()

esp32.close()

cv2.destroyAllWindows()

face_mesh.close()

print("System stopped.")