import streamlit as st
import numpy as np
import cv2
import time

from volume_builder import build_volume
from segmentation import segment_femur
from predictor import predict_implant_size
from visualization import visualize_3d
from database import init_db, save_record, get_all_records

init_db()

st.set_page_config(layout="wide")
st.title("AI-Based Femur Implant Planning System")

col1, col2 = st.columns(2)

with col1:
    patient_id = st.text_input("Patient ID")

with col2:
    doctor_name = st.text_input("Doctor Name")

uploaded_files = st.file_uploader(
    "Upload CT Scan Slices",
    type=["png", "jpg", "jpeg"],
    accept_multiple_files=True
)

if uploaded_files and patient_id:

    slices = []
    preview_images = []

    for file in uploaded_files:
        file_bytes = file.read()

        if len(file_bytes) == 0:
            continue

        image = cv2.imdecode(
            np.frombuffer(file_bytes, np.uint8),
            cv2.IMREAD_GRAYSCALE
        )

        if image is None:
            continue

        preview_images.append(image)
        slices.append(image)

    if len(slices) == 0:
        st.error("No valid images detected.")
        st.stop()

    st.subheader("Uploaded Slices Preview")
    preview_cols = st.columns(min(4, len(preview_images)))

    for i in range(min(4, len(preview_images))):
        preview_cols[i].image(preview_images[i], caption=f"Slice {i+1}")

    st.info("Building 3D Volume...")
    time.sleep(1)

    volume = build_volume(slices)

    st.info("Running 3D U-Net Segmentation...")
    progress = st.progress(0)

    for i in range(100):
        time.sleep(0.01)
        progress.progress(i + 1)

    femur_mask = segment_femur(volume)
    st.write("Mask shape:", femur_mask.shape)
    st.write("Mask voxel count:", np.sum(femur_mask))
    st.write("Mask shape:", femur_mask.shape)

    rod_size, confidence = predict_implant_size(femur_mask)

    save_record(
        patient_id,
        doctor_name,
        len(uploaded_files),
        rod_size,
        confidence
    )

    st.success("AI Processing Completed")

    colA, colB = st.columns(2)

    with colA:
        st.metric("Rod Length (mm)", rod_size)
        st.metric("Confidence (%)", confidence)

    with colB:
        fig = visualize_3d(femur_mask)
        st.plotly_chart(fig, use_container_width=True)

st.subheader("Stored Patient Records")

records = get_all_records()

if records:
    st.table(records)