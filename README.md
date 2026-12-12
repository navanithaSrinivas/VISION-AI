# VISION.AI — Intelligent Object Detection & Tracking

An AI-powered computer vision application built using YOLO11, OpenCV and Streamlit. VISION.AI detects objects in images and videos, tracks objects across video frames, and provides visual analytics and downloadable reports.

## Features
## Application Preview

![VISION.AI Dashboard](screenshots/dashboard.png)

- **Image Detection:** Detect and classify multiple objects in uploaded images.
- **Video Detection:** Process uploaded videos and annotate detected objects.
- **Multi-Object Tracking:** Assign tracking IDs to detected objects across video frames.
- **Analytics Dashboard:** Explore detection statistics, object distributions and confidence scores.
- **Detection History:** Store and review previous detection sessions using SQLite.
- **CSV Reports:** Export detection results and tracking summaries.
- **Processed Video Export:** Download annotated videos.

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Core programming |
| YOLO11 | Object detection |
| Ultralytics Tracker | Object tracking |
| OpenCV | Video and image processing |
| Streamlit | Web application |
| Pandas | Data analysis |
| SQLite | Detection history |
| FFmpeg | Video encoding |

## Project Structure

```text
AI_Vision_Assistant/
├── app.py
├── detector.py
├── history.py
├── requirements.txt
├── README.md
├── .gitignore
└── sample_images/
```

## Installation

1. Clone the repository:

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

2. Navigate into the project:

```bash
cd AI_Vision_Assistant
```

3. Create a virtual environment:

```bash
python -m venv venv
```

4. Activate it on Windows:

```bash
venv\Scripts\activate
```

5. Install dependencies:

```bash
pip install -r requirements.txt
```

6. Run the application:

```bash
streamlit run app.py
```

The YOLO model weights are downloaded by Ultralytics when required.

## Application Modules

- Overview
- Image Detection
- Video Detection
- Analytics
- Detection History
- About Project

## Future Improvements

- Improved tracking consistency in crowded scenes.
- Real-time webcam detection.
- Advanced object analytics.
- Custom-trained object detection models.

## Author

AI & ML Engineering Student

## License

This project uses Ultralytics YOLO under its AGPL-3.0 licensing terms. Review the applicable license obligations before distributing the project.
