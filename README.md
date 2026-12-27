# 🌿 Automated Plant Disease Detection Using Deep Learning and Cloud Deployment

An end-to-end **Computer Vision & Precision Agriculture** system that detects plant leaf diseases in real time, explains predictions visually with **Grad-CAM**, and provides actionable agronomist treatment recommendations via a lightweight **Streamlit** web app.

## 📋 Executive Summary
- **Problem:** Manual crop disease inspection is slow and error-prone, risking severe yield loss from fast-spreading pathogens like *Late Blight*.
- **Solution:** Trained and benchmarked a **Baseline Custom CNN** against two fine-tuned transfer learning architectures (**MobileNetV2** and **ResNet50V2**) on the **PlantVillage** dataset (`emmarex/plantdisease`).
- **Rigor & Validation:** Strict MD5 deduplication and zero-leakage stratified 70/15/15 splits, 5-fold stratified cross-validation, balanced class weights, 1,000-resample Bootstrap 95% Confidence Intervals, McNemar's significance test, crop/minority-class fairness audits, and lighting/noise distribution-shift stress tests.
- **Deployment:** Modular Streamlit web app (`app.py`, `gradcam_utils.py`, `disease_info.py`) ready for **Streamlit Community Cloud** with live Grad-CAM overlays, latency tracking, low-confidence guardrails, and treatment advice.

## 📂 Repository Structure
- `Plant_Disease_Detection_Deep_Learning.ipynb` — Complete EDA, quality audit, modeling, CV, statistical significance, Grad-CAM, stress testing, and artifact export notebook.
- `app.py` — Main Streamlit web application UI.
- `gradcam_utils.py` — Modular preprocessing and Grad-CAM heatmap generation module.
- `disease_info.py` — Agronomist disease cause, treatment, and prevention knowledge base.
- `best_plant_disease_model.h5` & `model_metadata.json` — Exported lightweight deployment model (<15 MB) and metadata.
- `Project_Report_Plant_Disease.md` — Auto-generated evaluation and technical report.
- `requirements.txt` — Python dependencies (`opencv-python-headless` for seamless cloud Linux hosting).

## 🚀 Run Locally
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Place `best_plant_disease_model.h5` and `model_metadata.json` (exported from Colab) in the root folder.
3. Launch Streamlit:
   ```bash
   python -m streamlit run app.py
   ```

## ☁️ Cloud Deployment (Streamlit Community Cloud)
Because `best_plant_disease_model.h5` (`MobileNetV2`) is saved with `include_optimizer=False` (~10–12 MB), it uploads directly to GitHub under the 25 MB limit and deploys cleanly on **share.streamlit.io** (select Python 3.11 in Advanced Settings when deploying).

## 🛡️ Production Limitations & Monitoring Plan
- **Domain Gap:** PlantVillage uses single leaves on uniform backgrounds; real field photos with harsh lighting or clutter trigger a `<65%` confidence warning prompting a retake or agronomist review.
- **Retraining:** Log low-confidence uploads into an agronomist labeling queue and trigger incremental fine-tuning whenever field accuracy drifts >3%.
