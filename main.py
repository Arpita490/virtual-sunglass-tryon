import streamlit as st
import cv2
import mediapipe as mp
import numpy as np
import time
from PIL import Image
from datetime import datetime

# ---------------- Page Config ----------------
st.set_page_config(page_title="Virtual Sunglass Try-On", layout="centered")
st.title("🕶️ AI-Based Virtual Sunglass Try-On")
st.write("Welcome! Try sunglasses virtually using AI 👓")

# ---------------- Start Choice ----------------
start_choice = st.radio(
    "Do you want to try sunglasses?",
    ["No", "Yes"]
)

if start_choice == "No":
    st.info("Thank you for visiting 😊")
    st.stop()

# ---------------- Sunglass Selection ----------------
style = st.selectbox(
    "Choose Sunglass Style",
    ["style1", "style2", "style3"]
)

sg_path = f"sunglasses/{style}.png"
sg_image = cv2.imread(sg_path, cv2.IMREAD_UNCHANGED)

if sg_image is None:
    st.error("Sunglass image not found!")
    st.stop()

# ---- Ensure Alpha Channel ----
if sg_image.shape[2] == 3:
    sg_image = cv2.cvtColor(sg_image, cv2.COLOR_BGR2BGRA)

# ---------------- Style Config ----------------
STYLE_CONFIG = {
    "style1": {"scale": 2.7, "y_offset": -0.15},  # adjust per image
    "style2": {"scale": 2.2, "y_offset": -0.05},  # perfect
    "style3": {"scale": 2.3, "y_offset": -0.08}
}

scale = STYLE_CONFIG[style]["scale"]
y_offset = STYLE_CONFIG[style]["y_offset"]

# ---------------- Accuracy / Score Tracking ----------------
total_frames = 0

CENTER_THRESHOLD = 60
SIZE_THRESHOLD = 0.50

# ---------------- MediaPipe Setup ----------------
mp_face_mesh = mp.solutions.face_mesh
face_mesh = mp_face_mesh.FaceMesh(
    static_image_mode=False,
    max_num_faces=1,
    refine_landmarks=True,
    min_detection_confidence=0.5,
    min_tracking_confidence=0.5
)

# ---------------- Overlay Function ----------------
def overlay_sunglass(frame, overlay, x, y, width):
    overlay = cv2.resize(
        overlay,
        (width, int(width * overlay.shape[0] / overlay.shape[1]))
    )
    h, w, _ = overlay.shape
    fh, fw, _ = frame.shape
    for i in range(h):
        for j in range(w):
            if x + j < 0 or y + i < 0 or x + j >= fw or y + i >= fh:
                continue
            alpha = overlay[i, j, 3] / 255.0
            frame[y+i, x+j] = (
                alpha * overlay[i, j, :3] +
                (1 - alpha) * frame[y+i, x+j]
            )
    return frame

# ---------------- Session State ----------------
if "camera_on" not in st.session_state:
    st.session_state.camera_on = False

frame_window = st.empty()

# ---------------- Controls ----------------
col1, col2, col3 = st.columns(3)

with col1:
    if st.button("▶ Start Camera"):
        st.session_state.camera_on = True

with col2:
    if st.button("⏹ Stop Camera"):
        st.session_state.camera_on = False

with col3:
    take_photo = st.button("📸 Take Photo")

# ---------------- Webcam Logic ----------------
if st.session_state.camera_on:
    cap = cv2.VideoCapture(0)

    try:
        while st.session_state.camera_on:
            ret, frame = cap.read()
            if not ret:
                st.warning("Camera not accessible.")
                break

            rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            results = face_mesh.process(rgb)

            alignment_score_percent = None  # default

            if results.multi_face_landmarks:
                ih, iw, _ = frame.shape
                face = results.multi_face_landmarks[0]

                # -------- Eye Centers --------
                left_eye_x = int((face.landmark[33].x + face.landmark[133].x) * iw / 2)
                left_eye_y = int((face.landmark[33].y + face.landmark[133].y) * ih / 2)

                right_eye_x = int((face.landmark[362].x + face.landmark[263].x) * iw / 2)
                right_eye_y = int((face.landmark[362].y + face.landmark[263].y) * ih / 2)

                eye_center_x = (left_eye_x + right_eye_x) // 2
                eye_center_y = (left_eye_y + right_eye_y) // 2

                eye_distance = int(np.hypot(
                    right_eye_x - left_eye_x,
                    right_eye_y - left_eye_y
                ))

                # -------- Sunglass Size & Position --------
                sg_width = int(scale * eye_distance)
                sg_height = int(sg_width * sg_image.shape[0] / sg_image.shape[1])

                x = eye_center_x - sg_width // 2
                y = eye_center_y - int((0.5 + y_offset) * sg_height)

                frame = overlay_sunglass(frame, sg_image, x, y, sg_width)

                # -------- Dynamic Alignment Score --------
                center_error = np.hypot(sg_width//2 + x - eye_center_x,
                                        sg_height//2 + y - eye_center_y)
                size_error = abs(sg_width - eye_distance * scale) / (eye_distance * scale)

                # Smooth per-frame score between 0-1
                center_factor = max(0, 1 - center_error / (2 * CENTER_THRESHOLD))
                size_factor = max(0, 1 - size_error / (2 * SIZE_THRESHOLD))
                alignment_score = (center_factor + size_factor) / 2
                alignment_score_percent = alignment_score * 100

            # -------- Display Frame & Score --------
            frame_window.image(frame, channels="BGR")
            if alignment_score_percent is not None:
                st.markdown(f"### 🎯 Alignment Score: **{alignment_score_percent:.2f}%**")

            # -------- Take Photo --------
            if take_photo:
                filename = f"sunglass_{style}_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
                img = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                Image.fromarray(img).save(filename)
                st.success(f"Saved: {filename}")
                take_photo = False

            time.sleep(0.03)

    finally:
        cap.release()
        cv2.destroyAllWindows()
        st.info("Camera released safely.")

else:
    st.write("Click **Start Camera** to begin.")
