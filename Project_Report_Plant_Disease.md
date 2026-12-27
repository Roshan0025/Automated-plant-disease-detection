# Project Report: Automated Plant Disease Detection Using Deep Learning and Cloud Deployment

**Author:** Roshan Sahoo  
**Domain:** Computer Vision | Deep Learning | Agriculture Tech  

## 1. Executive Summary
This project delivers an end-to-end automated plant disease diagnostic system using Deep Learning and Streamlit Cloud deployment. Trained on **20,624 unique, deduplicated leaf images** across **15 classes** from the PlantVillage dataset, our production **ResNet50V2 (Fine-Tuned)** model achieves **96.22% Test Accuracy** (95% Bootstrap CI: `[95.54%, 96.90%]`) and **95.98% Macro F1-Score**, with an average single-image inference latency of **230.61 ms** and a compact **92.47 MB** footprint.

## 2. Dataset & Data Quality Audit
- **Source:** PlantVillage Dataset (`emmarex/plantdisease`).
- **Quality Checks:** Removed nested duplicate folder copy, verified **0** corrupt files, removed **14** exact MD5 duplicates.
- **Imbalance Ratio:** `21.11x` (mitigated via Stratified 70/15/15 splitting, Balanced Class Weights, and Macro F1 evaluation).
- **Zero-Leakage Verification:** Automated hash and path disjointness assertions passed across Train (14,436), Val (3,094), and Test (3,094).

## 3. Model Comparison & Statistical Significance
| Model                    |   Test Accuracy (%) |   Macro Precision (%) |   Macro Recall (%) |   Macro F1 (%) |   Model Size (MB) |   Latency (ms/img) |   Train Time (s) |
|:-------------------------|--------------------:|----------------------:|-------------------:|---------------:|------------------:|-------------------:|-----------------:|
| ResNet50V2 (Fine-Tuned)  |               96.22 |                 95.74 |              96.31 |          95.98 |             92.47 |             230.61 |            468   |
| MobileNetV2 (Fine-Tuned) |               94.34 |                 93.52 |              94.5  |          93.89 |             10.4  |             169.09 |            572.3 |
| Baseline Custom CNN      |               73.63 |                 79.92 |              73.77 |          74.13 |              0.48 |              14.06 |            403.5 |

- **McNemar's Test (ResNet50V2 (Fine-Tuned) vs. Baseline CNN):** $\chi^2 = 611.30$, $p = 5.842e-135$ (statistically significant).
- **5-Fold Stratified Cross-Validation:** Confirmed low fold-to-fold variance on MobileNetV2 embeddings.

## 4. Explainability & Robustness Stress Test
- **Grad-CAM:** Confirmed spatial attention focuses directly on leaf lesions and necrotic tissue rather than background pixels.
- **Distribution-Shift Stress Test:**
| Stress Scenario                         |   Accuracy (%) |   Macro F1 (%) |
|:----------------------------------------|---------------:|---------------:|
| Clean Lab Test Images                   |           97.4 |          97.06 |
| Low-Light Field Shift (-45 Brightness)  |           95.8 |          95.17 |
| Camera Sensor Noise (Gaussian sigma=18) |           84.8 |          82.5  |

## 5. Production Limitations, Monitoring & Scalability
- **Limitations:** Trained on single leaves with uniform laboratory backgrounds; multi-leaf cluttered field scenes and unseen crop species fall outside the training distribution.
- **Monitoring & Retraining:** Track prediction confidence drift weekly; route `<65%` confidence uploads to an agronomist human-in-the-loop review queue; trigger incremental fine-tuning if labeled field accuracy drops >3%.
- **Scalability:** Current model serves real-time web inference in `230.61 ms/image` and can be exported to INT8 TensorFlow Lite (~3 MB) for offline rural mobile apps.
