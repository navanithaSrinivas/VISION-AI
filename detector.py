
from ultralytics import YOLO
import cv2
import subprocess
import imageio_ffmpeg
import numpy as np
import pandas as pd
import os
import tempfile

from PIL import Image


# ==========================================
# 1. LOAD YOLO MODEL
# ==========================================

model = YOLO("yolo11n.pt")


# ==========================================
# 2. IMAGE OBJECT DETECTION
# ==========================================

def detect_objects(image):

    image = image.convert("RGB")

    image_array = cv2.cvtColor(
        np.array(image),
        cv2.COLOR_RGB2BGR
    )

    results = model(image_array, verbose=False)

    annotated_image = results[0].plot()

    annotated_image = cv2.cvtColor(
        annotated_image,
        cv2.COLOR_BGR2RGB
    )

    detections = []

    for result in results:
        for box in result.boxes:

            class_id = int(box.cls[0])
            class_name = model.names[class_id]
            confidence = float(box.conf[0])

            detections.append({
                "Object": class_name,
                "Confidence": round(confidence * 100, 2)
            })

    df = pd.DataFrame(
        detections,
        columns=["Object", "Confidence"]
    )

    return Image.fromarray(annotated_image), df


# ==========================================
# 3. VIDEO OBJECT DETECTION + TRACKING
# ==========================================

def detect_video(video_bytes):

    input_path = None
    raw_path = None
    final_path = None

    cap = None
    writer = None

    try:

        # Create a fresh tracking model for each video.
        # This prevents tracking IDs from carrying over
        # between separate uploaded videos.

        tracking_model = YOLO("yolo11n.pt")

        # Save uploaded video

        with tempfile.NamedTemporaryFile(
            suffix=".mp4",
            delete=False
        ) as temp:

            temp.write(video_bytes)
            input_path = temp.name

        cap = cv2.VideoCapture(input_path)

        if not cap.isOpened():
            raise ValueError("Cannot open uploaded video.")

        fps = cap.get(cv2.CAP_PROP_FPS)

        if fps <= 0:
            fps = 20

        width = int(cap.get(cv2.CAP_PROP_FRAME_WIDTH))
        height = int(cap.get(cv2.CAP_PROP_FRAME_HEIGHT))

        # Resize large videos

        if width > 960:

            scale = 960 / width

            width = 960
            height = int(height * scale)

        # Ensure even dimensions

        width = width - (width % 2)
        height = height - (height % 2)

        with tempfile.NamedTemporaryFile(
            suffix=".mp4",
            delete=False
        ) as temp:

            raw_path = temp.name

        fourcc = cv2.VideoWriter_fourcc(*"mp4v")

        writer = cv2.VideoWriter(
            raw_path,
            fourcc,
            fps,
            (width, height)
        )

        if not writer.isOpened():
            raise RuntimeError("Video writer failed.")

        detections = []

        frame_number = 0
        max_frames = int(cap.get(cv2.CAP_PROP_FRAME_COUNT))

        # Process video frame by frame

        while frame_number < max_frames:

            success, frame = cap.read()

            if not success:
                break

            frame = cv2.resize(
                frame,
                (width, height)
            )

            # YOLO TRACKING WITH BYTETRACK
            person_class_id = 0
            results = tracking_model.track(
                 frame,
                 persist=True,
                 tracker="ultralytics-tracker.yaml",
                 classes=[person_class_id],
                 conf=0.25,
                 imgsz=960,
                 verbose=False
         )

            result = results[0]

            # Draw bounding boxes and tracking IDs

            annotated = result.plot()

            writer.write(annotated)

            # Extract tracking information

            for box in result.boxes:

                class_id = int(box.cls[0])
                class_name = tracking_model.names[class_id]

                confidence = float(box.conf[0])

                # Get tracking ID

                if box.id is not None:
                    tracking_id = int(box.id[0].item())
                else:
                    tracking_id = None

                detections.append({

                    "Frame": frame_number + 1,

                    "Tracking ID": tracking_id,

                    "Object": class_name,

                    "Confidence": round(
                        confidence * 100,
                        2
                    )

                })

            frame_number += 1

        # Release video resources

        cap.release()
        cap = None

        writer.release()
        writer = None

        # ======================================
        # 4. CONVERT VIDEO TO H.264
        # ======================================

        with tempfile.NamedTemporaryFile(
            suffix=".mp4",
            delete=False
        ) as temp:

            final_path = temp.name

        ffmpeg = imageio_ffmpeg.get_ffmpeg_exe()

        subprocess.run(
            [
                ffmpeg,
                "-y",
                "-i", raw_path,
                "-c:v", "libx264",
                "-preset", "ultrafast",
                "-pix_fmt", "yuv420p",
                "-movflags", "+faststart",
                "-an",
                final_path
            ],
            check=True,
            capture_output=True
        )

        with open(final_path, "rb") as file:
            processed_video = file.read()

        # Create tracking results DataFrame

        df = pd.DataFrame(
            detections,
            columns=[
                "Frame",
                "Tracking ID",
                "Object",
                "Confidence"
            ]
        )

        return processed_video, df, frame_number

    finally:

        if cap is not None:
            cap.release()

        if writer is not None:
            writer.release()

        for path in (
            input_path,
            raw_path,
            final_path
        ):

            if path and os.path.exists(path):
                os.remove(path)
