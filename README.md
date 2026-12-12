# 👁️ VISION.AI — Intelligent Object Detection & Tracking

An AI-powered computer vision application built using **YOLO11, OpenCV, Python and Streamlit**.

VISION.AI enables users to detect objects in images, analyze videos, perform real-time webcam detection, track objects across video frames, and explore detection insights through an interactive analytics dashboard.

## 🚀 Features

### 1. Image Detection
- Upload images and detect multiple objects.
- Display annotated images with detection labels and confidence scores.
- View object counts and detection summaries.
- Export detection results as CSV.

### 2. Video Detection
- Upload and process video files.
- Detect and annotate objects across video frames.
- Track people across frames using tracking IDs.
- View detection statistics and download processed videos.

### 3. Live Webcam Detection
- Perform real-time object detection using a webcam.
- Adjust the detection confidence threshold.
- View live detection metrics and activity information.
- Save webcam detection sessions.

### 4. Advanced Analytics Dashboard
- View detection statistics and performance metrics.
- Filter historical activity by date.
- Analyze object distributions and confidence scores.
- Explore source comparisons and detection trends.
- Export analytics reports in CSV and PDF formats.

### 5. Detection History
- Store detection sessions using SQLite.
- Review previous image, video and webcam sessions.
- View detection summaries and historical statistics.
- Export history as CSV and PDF reports.
- Clear stored detection history when required.

## 🖥️ Application Preview

## 🖥️ Application Preview

### 1. Overview Dashboard
![VISION.AI Dashboard](screenshots/dashboard.png)

### 2. Image Detection
![Image Detection](screenshots/image-detection.png)

### 3. Video Detection
![Video Detection](screenshots/video-detection.png)

### 4. Live Webcam Detection
![Live Webcam Detection](screenshots/webcam-detection.png)

### 5. Analytics Dashboard
![Analytics Dashboard](screenshots/analytics.png)

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| YOLO11 | Object detection |
| Ultralytics | Detection and tracking |
| OpenCV | Image and video processing |
| Streamlit | Interactive web application |
| Pandas | Data analysis and processing |
| SQLite | Detection history storage |
| FFmpeg | Video encoding and processing |
| ReportLab | PDF report generation |

## 📂 Project Structure

```text
AI_Vision_Assistant/
│
├── app.py
├── detector.py
├── history.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── screenshots/
│   └── dashboard.png
│
└── sample_images/
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/navanithaSrinivas/VISION-AI
```

### 2. Navigate to the project directory

```bash
cd AI_Vision_Assistant
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the environment (Windows)

```bash
venv\Scripts\activate
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

### 6. Run the application

```bash
python -m streamlit run app.py
```

The application will open in your browser.

**Note:** Ultralytics downloads the required YOLO model weights when they are first needed. A working internet connection may be required for the initial download.

## 🧩 Application Modules

- Overview
- Image Detection
- Video Detection
- Live Webcam Detection
- Analytics
- Detection History
- About Project

## 🔮 Future Improvements

- Custom-trained object detection models.
- Improved tracking performance in crowded environments.
- Additional detection categories and analytical visualizations.
- Cloud-based storage and user authentication.
- Advanced model performance evaluation.

## 👩‍💻 Author

**Navanitha Srinivas**  
AI & ML Engineering Student

## 📄 License

This project uses Ultralytics YOLO. Review the applicable AGPL-3.0 licensing terms and obligations before distributing the project or deploying it commercially.
