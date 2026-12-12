
import streamlit as st
import pandas as pd
from PIL import Image

from history import create_table, save_history, get_history, clear_history
from detector import detect_objects, detect_video


# ==========================================
# 1. PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="VISION // AI LAB",
    page_icon="👁️",
    layout="wide",
    initial_sidebar_state="expanded"
)

create_table()


# ==========================================
# 2. SESSION STATE
# ==========================================

defaults = {
    "image_result": None,
    "image_detections": None,
    "image_filename": None,
    "video_result": None,
    "video_detections": None,
    "video_frames": 0,
    "video_filename": None,
    "main_navigation": "Overview"
}

for key, value in defaults.items():
    if key not in st.session_state:
        st.session_state[key] = value


# ==========================================
# 3. NAVIGATION FUNCTION
# ==========================================

page_options = [
    "Overview",
    "Image Detection",
    "Video Detection",
    "Analytics",
    "Detection History",
    "About Project"
]


def navigate_to(target):
    """Change the sidebar navigation selection."""
    st.session_state["main_navigation"] = target


# ==========================================
# 4. INDUSTRIAL UI DESIGN
# ==========================================

st.markdown("""
<style>

/* Main application */

.stApp {
    background: #101310;
    color: #e8eee5;
    font-family: 'Arial', sans-serif;
}

/* Hide Streamlit decoration */

#MainMenu {
    visibility: hidden;
}

footer {
    visibility: hidden;
}

header[data-testid="stHeader"] {
    background: transparent;
}

/* Sidebar */

[data-testid="stSidebar"] {
    background: #171c17;
    border-right: 1px solid #303a2e;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

/* Sidebar text */

[data-testid="stSidebar"] p,
[data-testid="stSidebar"] label {
    color: #c2cbbb !important;
}

/* Radio navigation */

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    background: transparent;
    padding: 9px 12px;
    border-radius: 7px;
    transition: 0.2s;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #283126;
}

/* Headings */

h1, h2, h3 {
    color: #edf4e8 !important;
    font-weight: 700 !important;
    letter-spacing: -0.5px;
}

/* Paragraphs */

p {
    color: #aab5a5;
}

/* Main containers */

.block-container {
    padding-top: 2.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

/* Hero section */

.hero {
    background: linear-gradient(110deg, #20291f, #171e18);
    border: 1px solid #3a4934;
    border-radius: 14px;
    padding: 35px;
    margin-bottom: 28px;
    position: relative;
    overflow: hidden;
}

.hero-tag {
    color: #a6ed58;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-bottom: 17px;
}

.hero h1 {
    font-size: 42px;
    margin: 0;
    line-height: 1.15;
}

.hero h1 span {
    color: #a6ed58;
}

.hero p {
    font-size: 15px;
    max-width: 650px;
    line-height: 1.7;
    margin-top: 15px;
}

.hero-footer {
    margin-top: 26px;
    padding-top: 16px;
    border-top: 1px solid #394536;
    color: #a6b29e;
    font-size: 11px;
    letter-spacing: 1px;
}

/* Section labels */

.section-label {
    color: #a6ed58;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 20px;
    margin-bottom: 12px;
}

/* Information cards */

.info-card {
    background: #1b221b;
    border: 1px solid #343f31;
    border-radius: 11px;
    padding: 21px;
    min-height: 125px;
}

.info-card .number {
    font-size: 27px;
    font-weight: 700;
    color: #a6ed58;
}

.info-card .card-title {
    color: #d9e2d3;
    font-size: 13px;
    margin-top: 8px;
}

.info-card .card-caption {
    color: #84917e;
    font-size: 11px;
    margin-top: 5px;
}

/* Feature cards */

.feature-card {
    background: #1a211a;
    border: 1px solid #34402f;
    border-radius: 10px;
    padding: 22px;
    min-height: 160px;
}

.feature-icon {
    font-size: 25px;
    margin-bottom: 12px;
}

.feature-title {
    color: #e4ecdf;
    font-size: 16px;
    font-weight: 700;
}

.feature-description {
    color: #94a18e;
    font-size: 12px;
    line-height: 1.7;
    margin-top: 8px;
}

/* Streamlit buttons */

.stButton > button {
    background: #a6ed58;
    color: #101710;
    border: none;
    border-radius: 6px;
    padding: 10px 22px;
    font-weight: 700;
    transition: 0.2s;
}

.stButton > button:hover {
    background: #c0ff7b;
    color: #101710;
    border: none;
}

/* Download buttons */

.stDownloadButton > button {
    background: #283427;
    color: #b8f27b;
    border: 1px solid #526448;
    border-radius: 6px;
}

.stDownloadButton > button:hover {
    background: #364832;
    color: white;
    border-color: #a6ed58;
}

/* File uploader */

[data-testid="stFileUploader"] {
    background: #1b221b;
    border: 1px dashed #627653;
    border-radius: 10px;
    padding: 12px;
}

/* Metrics */

[data-testid="stMetric"] {
    background: #1b221b;
    border: 1px solid #354130;
    padding: 17px;
    border-radius: 9px;
}

[data-testid="stMetricLabel"] {
    color: #aab8a2 !important;
}

[data-testid="stMetricValue"] {
    color: #a6ed58 !important;
}

/* Dataframes */

[data-testid="stDataFrame"] {
    border: 1px solid #394535;
    border-radius: 8px;
}

/* Tabs */

.stTabs [data-baseweb="tab-list"] {
    gap: 15px;
    border-bottom: 1px solid #354130;
}

.stTabs [data-baseweb="tab"] {
    color: #aab5a5;
}

.stTabs [aria-selected="true"] {
    color: #a6ed58 !important;
}

/* Dividers */

hr {
    border-color: #34402f;
}

/* Status */

.status {
    display: inline-block;
    background: #263b22;
    color: #a6ed58;
    padding: 6px 12px;
    border-radius: 5px;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1px;
}

.small-text {
    color: #81907a;
    font-size: 11px;
    letter-spacing: 1px;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# 5. SIDEBAR NAVIGATION
# ==========================================

with st.sidebar:

    st.markdown("""
    <div style="padding: 8px 5px 25px 5px;">
        <div style="font-size:30px;">◈</div>
        <div style="font-size:19px;font-weight:800;color:#e8eee5;">
            VISION<span style="color:#a6ed58;">.AI</span>
        </div>
        <div style="font-size:9px;letter-spacing:2px;color:#83917c;">
            COMPUTER VISION LAB
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-label">WORKSPACE</div>',
        unsafe_allow_html=True
    )

    # One controlled navigation widget.
    page = st.radio(
        "Navigation",
        page_options,
        key="main_navigation",
        label_visibility="collapsed"
    )

    st.divider()

    st.markdown("""
    <div style="background:#20291f;padding:15px;border-radius:8px;">
        <div style="color:#a6ed58;font-size:10px;letter-spacing:1px;">
            SYSTEM STATUS
        </div>
        <div style="color:#dce7d5;font-size:13px;margin-top:9px;">
            ● Detection Engine Ready
        </div>
        <div style="color:#83917c;font-size:10px;margin-top:5px;">
            YOLO11N // OPENCV
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div style="margin-top:35px;color:#657260;'
        'font-size:10px;letter-spacing:1px;">'
        'VISION LAB v2.0<br>POWERED BY YOLO11</div>',
        unsafe_allow_html=True
    )


# ==========================================
# 6. REUSABLE PAGE HEADER
# ==========================================

def page_header(tag, heading, description):

    st.markdown(f"""
    <div class="section-label">{tag}</div>
    <h1 style="margin-top:0;">{heading}</h1>
    <p style="margin-top:-5px;margin-bottom:25px;">
        {description}
    </p>
    """, unsafe_allow_html=True)


# ==========================================
# 7. OVERVIEW PAGE
# ==========================================

if page == "Overview":

    st.markdown("""
    <style>
    .overview-hero {
        padding: 38px;
        border-radius: 22px;
        background: linear-gradient(120deg, #202522, #111613);
        border: 1px solid #39443c;
        margin-bottom: 25px;
    }

    .hero-label {
        color: #b6f36b;
        font-size: 12px;
        letter-spacing: 3px;
        font-weight: 700;
    }

    .hero-title {
        color: #f3f5ef;
        font-size: 48px;
        font-weight: 800;
        line-height: 1.1;
        margin: 15px 0;
    }

    .hero-title span {
        color: #b6f36b;
    }

    .hero-desc {
        color: #a6afa7;
        font-size: 16px;
        max-width: 650px;
    }

    .launch-card {
        background: #1b211d;
        border: 1px solid #343e36;
        border-radius: 16px;
        padding: 22px;
        min-height: 155px;
    }

    .launch-icon {
        font-size: 27px;
        margin-bottom: 12px;
    }

    .launch-title {
        color: #f0f3ed;
        font-size: 19px;
        font-weight: 700;
    }

    .launch-desc {
        color: #9ba69d;
        font-size: 13px;
        margin-top: 8px;
    }

    .status-card {
        background: #1b211d;
        border: 1px solid #343e36;
        padding: 18px;
        border-radius: 14px;
    }

    .status-value {
        color: #b6f36b;
        font-size: 23px;
        font-weight: 800;
    }

    .status-caption {
        color: #9ba69d;
        font-size: 12px;
    }
    </style>

    <div class="overview-hero">
        <div class="hero-label">VISION SYSTEMS / 001</div>
        <div class="hero-title">
            SEE MORE.<br>
            <span>UNDERSTAND BETTER.</span>
        </div>
        <div class="hero-desc">
            An intelligent computer vision workspace powered by
            YOLO11 and OpenCV. Detect objects, analyse visual data
            and turn pixels into meaningful insights.
        </div>
    </div>
    """, unsafe_allow_html=True)

    image_df = st.session_state.image_detections
    video_df = st.session_state.video_detections

    image_total = len(image_df) if image_df is not None else 0
    video_total = len(video_df) if video_df is not None else 0

    total_detections = image_total + video_total

    st.markdown(
        '<div class="section-label">SYSTEM OVERVIEW</div>',
        unsafe_allow_html=True
    )

    c1, c2, c3 = st.columns(3)

    with c1:
        st.markdown(f"""
        <div class="status-card">
            <div class="status-caption">TOTAL DETECTIONS</div>
            <div class="status-value">{total_detections}</div>
        </div>
        """, unsafe_allow_html=True)

    with c2:
        st.markdown(f"""
        <div class="status-card">
            <div class="status-caption">IMAGE DETECTIONS</div>
            <div class="status-value">{image_total}</div>
        </div>
        """, unsafe_allow_html=True)

    with c3:
        st.markdown(f"""
        <div class="status-card">
            <div class="status-caption">VIDEO DETECTIONS</div>
            <div class="status-value">{video_total}</div>
        </div>
        """, unsafe_allow_html=True)

    st.write("")

    st.markdown(
        '<div class="section-label">WORKSPACE MODULES</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
        <div class="launch-card">
            <div class="launch-icon">▧</div>
            <div class="launch-title">Image Lab</div>
            <div class="launch-desc">
                Upload images and identify objects with AI-powered detection.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "OPEN IMAGE LAB",
            key="overview_image",
            use_container_width=True,
            on_click=navigate_to,
            args=("Image Detection",)
        )

    with col2:
        st.markdown("""
        <div class="launch-card">
            <div class="launch-icon">▶</div>
            <div class="launch-title">Video Lab</div>
            <div class="launch-desc">
                Analyse video frames and track detected objects.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "OPEN VIDEO LAB",
            key="overview_video",
            use_container_width=True,
            on_click=navigate_to,
            args=("Video Detection",)
        )

    with col3:
        st.markdown("""
        <div class="launch-card">
            <div class="launch-icon">◫</div>
            <div class="launch-title">Analytics</div>
            <div class="launch-desc">
                Explore detection counts, confidence scores and insights.
            </div>
        </div>
        """, unsafe_allow_html=True)

        st.button(
            "OPEN ANALYTICS",
            key="overview_analytics",
            use_container_width=True,
            on_click=navigate_to,
            args=("Analytics",)
        )

    st.write("")

    st.markdown(
        '<div class="section-label">TECHNOLOGY STACK</div>',
        unsafe_allow_html=True
    )

    t1, t2, t3 = st.columns(3)

    with t1:
        st.markdown("**YOLO11**")
        st.caption("Object detection engine")

    with t2:
        st.markdown("**OpenCV**")
        st.caption("Image and video processing")

    with t3:
        st.markdown("**Streamlit**")
        st.caption("Interactive application")

    st.divider()

    st.markdown("**SYSTEM ACTIVITY**")

    if total_detections > 0:
        st.success(
            f"Detection data available: {total_detections} objects detected."
        )
    else:
        st.info(
            "No detection activity yet. Start by opening Image Lab or Video Lab."
        )


# ==========================================
# 8. IMAGE DETECTION PAGE
# ==========================================

elif page == "Image Detection":

    page_header(
        "MODULE 01 // IMAGE ANALYSIS",
        "Image Intelligence",
        "Upload a visual input and let the detection engine analyze it."
    )

    uploaded_image = st.file_uploader(
        "UPLOAD IMAGE",
        type=["jpg", "jpeg", "png"],
        key="image_upload"
    )

    if uploaded_image:

        if st.session_state.image_filename != uploaded_image.name:
            st.session_state.image_result = None
            st.session_state.image_detections = None
            st.session_state.image_filename = uploaded_image.name

        image = Image.open(uploaded_image).convert("RGB")

        st.markdown(
            '<div class="section-label">INPUT PREVIEW</div>',
            unsafe_allow_html=True
        )

        st.image(
            image,
            caption="SOURCE IMAGE",
            use_container_width=True
        )

        if st.button("◈ RUN OBJECT DETECTION", key="image_button"):

            with st.spinner("YOLO11 is processing the image..."):

                try:
                    result_image, detections = detect_objects(image)

                    st.session_state.image_result = result_image
                    st.session_state.image_detections = detections

                    save_history(
                        "Image",
                        uploaded_image.name,
                        detections
                    )

                except Exception as error:
                    st.error(f"Image processing failed: {error}")

        if st.session_state.image_result is not None:

            result_image = st.session_state.image_result
            detections = st.session_state.image_detections

            st.divider()

            st.markdown(
                '<div class="section-label">DETECTION OUTPUT</div>',
                unsafe_allow_html=True
            )

            st.success("Image analysis completed successfully.")

            st.image(
                result_image,
                caption="YOLO11 DETECTION OUTPUT",
                use_container_width=True
            )

            if not detections.empty:

                a, b, c = st.columns(3)

                a.metric("TOTAL OBJECTS", len(detections))

                b.metric(
                    "OBJECT CATEGORIES",
                    detections["Object"].nunique()
                )

                c.metric(
                    "MEAN CONFIDENCE",
                    f'{detections["Confidence"].mean():.2f}%'
                )

                st.markdown(
                    '<div class="section-label">DETECTION RECORDS</div>',
                    unsafe_allow_html=True
                )

                st.dataframe(
                    detections,
                    use_container_width=True,
                    hide_index=True
                )

                left, right = st.columns(2)

                with left:
                    st.markdown("**OBJECT DISTRIBUTION**")
                    st.bar_chart(detections["Object"].value_counts())

                with right:
                    st.markdown("**EXPORT RESULTS**")
                    st.download_button(
                        "↓ DOWNLOAD CSV REPORT",
                        detections.to_csv(index=False),
                        "image_detection_report.csv",
                        "text/csv"
                    )

            else:
                st.warning("No objects detected in this image.")

    else:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">AWAITING VISUAL INPUT</div>
            <div class="feature-description">
                Upload a JPG, JPEG or PNG image to start
                object detection.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 9. VIDEO DETECTION PAGE
# ==========================================

elif page == "Video Detection":

    page_header(
        "MODULE 02 // VIDEO ANALYSIS",
        "Video Intelligence",
        "Analyze video frames and identify objects across time."
    )

    uploaded_video = st.file_uploader(
        "UPLOAD VIDEO",
        type=["mp4", "avi", "mov"],
        key="video_upload"
    )

    if uploaded_video:

        if st.session_state.video_filename != uploaded_video.name:
            st.session_state.video_result = None
            st.session_state.video_detections = None
            st.session_state.video_frames = 0
            st.session_state.video_filename = uploaded_video.name

        video_bytes = uploaded_video.getvalue()

        st.markdown(
            '<div class="section-label">SOURCE VIDEO</div>',
            unsafe_allow_html=True
        )

        st.video(video_bytes)

        st.caption("Full video processing enabled.")

        if st.button("◈ ANALYZE VIDEO", key="video_button"):

            with st.spinner("YOLO11 is analyzing video frames..."):

                try:
                    processed_video, detections, frames = detect_video(
                        video_bytes
                    )

                    st.session_state.video_result = processed_video
                    st.session_state.video_detections = detections
                    st.session_state.video_frames = frames

                    save_history(
                        "Video",
                        uploaded_video.name,
                        detections
                    )

                except Exception as error:
                    st.error(f"Video processing failed: {error}")

        if st.session_state.video_result is not None:

            processed_video = st.session_state.video_result
            detections = st.session_state.video_detections
            frames = st.session_state.video_frames

            st.divider()

            st.markdown(
                '<div class="section-label">PROCESSED VIDEO OUTPUT</div>',
                unsafe_allow_html=True
            )

            st.success("Video analysis completed successfully.")

            st.video(
                processed_video,
                format="video/mp4"
            )

            a, b, c = st.columns(3)

            a.metric("FRAMES PROCESSED", frames)

            b.metric("TOTAL DETECTIONS", len(detections))

            categories = (
                detections["Object"].nunique()
                if not detections.empty else 0
            )

            c.metric("OBJECT CATEGORIES", categories)

            if not detections.empty:

                st.markdown(
                    '<div class="section-label">FRAME ANALYSIS</div>',
                    unsafe_allow_html=True
                )

                st.dataframe(
                    detections,
                    use_container_width=True,
                    hide_index=True
                )

                left, right = st.columns(2)

                with left:
                    st.markdown("**OBJECT DISTRIBUTION**")
                    st.bar_chart(detections["Object"].value_counts())

                with right:
                    st.markdown("**EXPORT VIDEO REPORT**")

                    st.download_button(
                        "↓ DOWNLOAD CSV REPORT",
                        detections.to_csv(index=False),
                        "video_detection_report.csv",
                        "text/csv"
                    )

                st.download_button(
                    "↓ DOWNLOAD PROCESSED VIDEO",
                    processed_video,
                    "detected_video.mp4",
                    "video/mp4"
                )

            else:
                st.warning("No objects detected in the video.")

    else:
        st.markdown("""
        <div class="feature-card">
            <div class="feature-title">AWAITING VIDEO INPUT</div>
            <div class="feature-description">
                Upload an MP4, AVI or MOV video to start
                frame-by-frame object detection.
            </div>
        </div>
        """, unsafe_allow_html=True)


# ==========================================
# 10. ANALYTICS PAGE
# ==========================================

elif page == "Analytics":

    page_header(
        "MODULE 03 // DATA INTELLIGENCE",
        "Detection Analytics",
        "A detailed breakdown of your computer vision results."
    )

    image_df = st.session_state.image_detections
    video_df = st.session_state.video_detections

    available = []

    if image_df is not None and not image_df.empty:
        temp = image_df.copy()
        temp["Source"] = "Image"
        available.append(temp)

    if video_df is not None and not video_df.empty:
        temp = video_df.copy()
        temp["Source"] = "Video"
        available.append(temp)

    if not available:

        st.warning("NO DETECTION DATA AVAILABLE")

        st.write(
            "Run an image or video detection first. "
            "Your analytics will automatically appear here."
        )

    else:

        combined = pd.concat(available, ignore_index=True)

        total = len(combined)
        unique = combined["Object"].nunique()
        average = combined["Confidence"].mean()

        image_count = (
            len(image_df) if image_df is not None else 0
        )

        video_count = (
            len(video_df) if video_df is not None else 0
        )

        source_count = len(available)

        st.markdown("### PERFORMANCE OVERVIEW")

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("TOTAL OBJECTS", total)
        c2.metric("UNIQUE CATEGORIES", unique)
        c3.metric("AVERAGE CONFIDENCE", f"{average:.2f}%")
        c4.metric("DATA SOURCES", source_count)

        st.divider()

        st.markdown("### 01 / OBJECT FREQUENCY")

        object_counts = combined["Object"].value_counts()

        st.bar_chart(
            object_counts,
            color="#A6ED58"
        )

        st.divider()

        st.markdown("### 02 / CONFIDENCE ANALYSIS")

        confidence_data = combined["Confidence"].clip(0, 100)

        confidence_bins = pd.cut(
            confidence_data,
            bins=[-0.01, 20, 40, 60, 80, 100],
            labels=[
                "0–20%",
                "20–40%",
                "40–60%",
                "60–80%",
                "80–100%"
            ],
            include_lowest=True
        )

        confidence_counts = confidence_bins.value_counts().sort_index()

        st.bar_chart(
            confidence_counts,
            color="#B5D98B"
        )

        st.divider()

        st.markdown("### 03 / SOURCE COMPARISON")

        col1, col2 = st.columns(2)

        with col1:

            st.metric("IMAGE DETECTIONS", image_count)
            st.metric("VIDEO DETECTIONS", video_count)

            source_counts = pd.Series({
                "Image": image_count,
                "Video": video_count
            })

            st.bar_chart(
                source_counts,
                color="#A6ED58"
            )

        with col2:

            st.markdown("**OBJECT CATEGORY SUMMARY**")

            category_summary = (
                combined.groupby("Object")
                .agg(
                    Count=("Object", "size"),
                    Average_Confidence=("Confidence", "mean")
                )
                .reset_index()
            )

            category_summary["Average_Confidence"] = (
                category_summary["Average_Confidence"].round(2)
            )

            st.dataframe(
                category_summary,
                use_container_width=True,
                hide_index=True
            )

        st.divider()

        st.markdown("### 04 / COMPLETE DETECTION RECORDS")

        st.dataframe(
            combined,
            use_container_width=True,
            hide_index=True
        )

        st.download_button(
            "↓ EXPORT ANALYTICS REPORT",
            combined.to_csv(index=False),
            "vision_analytics.csv",
            "text/csv"
        )


# ==========================================
# 11. DETECTION HISTORY PAGE
# ==========================================

elif page == "Detection History":

    page_header(
        "MODULE 04 // ACTIVITY LOG",
        "Detection History",
        "Your previously completed image and video analyses."
    )

    history_df = get_history()

    if history_df.empty:

        st.info("No detection history available yet.")
        st.write("Complete an image or video analysis to see it here.")

    else:

        total_scans = len(history_df)
        total_objects = int(history_df["total_objects"].sum())

        image_scans = len(
            history_df[history_df["source"] == "Image"]
        )

        video_scans = len(
            history_df[history_df["source"] == "Video"]
        )

        c1, c2, c3, c4 = st.columns(4)

        c1.metric("TOTAL SCANS", total_scans)
        c2.metric("OBJECTS FOUND", total_objects)
        c3.metric("IMAGE SCANS", image_scans)
        c4.metric("VIDEO SCANS", video_scans)

        st.divider()

        st.markdown("### RECENT DETECTION ACTIVITY")

        st.dataframe(
            history_df,
            use_container_width=True,
            hide_index=True
        )

        st.divider()

        st.markdown("### ACTIVITY BREAKDOWN")

        left, right = st.columns(2)

        with left:
            st.markdown("**SCAN TYPES**")
            st.bar_chart(history_df["source"].value_counts())

        with right:
            st.markdown("**OBJECTS PER SCAN**")
            chart_data = history_df.set_index("id")["total_objects"]
            st.bar_chart(chart_data)

        st.divider()

        st.markdown("### EXPORT HISTORY")

        st.download_button(
            "↓ DOWNLOAD HISTORY CSV",
            history_df.to_csv(index=False),
            "detection_history.csv",
            "text/csv"
        )

        st.divider()

        st.markdown("### DATABASE MANAGEMENT")

        confirm_delete = st.checkbox(
            "I understand that clearing history permanently deletes all saved records."
        )

        if st.button("CLEAR DETECTION HISTORY"):

            if confirm_delete:
                clear_history()
                st.success("Detection history cleared.")
                st.rerun()

            else:
                st.warning(
                    "Please confirm before clearing history."
                )


# ==========================================
# 12. ABOUT PROJECT PAGE
# ==========================================

elif page == "About Project":

    page_header(
        "SYSTEM INFORMATION",
        "Inside the Vision Lab",
        "Understanding the technology behind the detection system."
    )

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">PROJECT OVERVIEW</div>
        <h1>AI VISION <span>ASSISTANT</span></h1>
        <p>
            An intelligent computer vision application designed
            to detect and identify multiple objects in images
            and videos using deep learning.
        </p>
    </div>
    """, unsafe_allow_html=True)

    st.markdown("### Technology Stack")

    technologies = [
        ("YOLO11", "Deep learning object detection model"),
        ("OpenCV", "Image and video processing"),
        ("Python", "Core programming language"),
        ("Streamlit", "Interactive web application"),
        ("Pandas", "Detection data and analytics"),
        ("FFmpeg", "Browser-compatible video encoding")
    ]

    for name, description in technologies:

        st.markdown(
            f"""
            <div class="info-card"
                 style="min-height:75px;margin-bottom:10px;">
                <div style="color:#a6ed58;font-weight:700;">
                    {name}
                </div>
                <div class="card-caption">
                    {description}
                </div>
            </div>
            """,
            unsafe_allow_html=True
        )

    st.markdown("### Core Capabilities")

    st.markdown("""
    - Image-based object detection
    - Video frame analysis
    - Bounding box visualization
    - Object classification
    - Confidence score extraction
    - Detection statistics and analytics
    - CSV report generation
    - Processed video export
    """)

    st.divider()

    st.markdown(
        '<p class="small-text">'
        'VISION.AI // BUILT WITH PYTHON + YOLO11'
        '</p>',
        unsafe_allow_html=True
    )


# ==========================================
# 13. FOOTER
# ==========================================

st.markdown("---")

st.markdown(
    """
    <div style="text-align:center;color:#66745f;
                font-size:10px;letter-spacing:2px;">
        VISION.AI &nbsp; // &nbsp;
        INTELLIGENT COMPUTER VISION &nbsp; // &nbsp;
        YOLO11
    </div>
    """,
    unsafe_allow_html=True
)
