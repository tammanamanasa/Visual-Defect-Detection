# 🔍 Visual Defect Detection for Manufacturing Quality Control

An AI-powered visual inspection system designed to identify manufacturing defects using Deep Learning and Anomaly Detection techniques.

## 📌 Project Overview

Visual Defect Detection is a computer vision-based quality inspection system that identifies abnormalities in industrial products by learning patterns from defect-free images.

The project uses **PatchCore**, an anomaly detection model, to detect defects and generate anomaly heatmaps that highlight suspicious regions in product images.

## 🎯 Objectives

- Automate visual quality inspection in manufacturing.
- Detect surface defects and product abnormalities.
- Identify defective regions using anomaly heatmaps.
- Reduce manual inspection effort.
- Improve manufacturing quality control.

## 🧠 Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| Deep Learning | PyTorch |
| Anomaly Detection | PatchCore |
| Framework | Anomalib |
| Dataset | MVTec AD |
| Backbone | Wide ResNet50-2 |
| Development Environment | PyCharm |

## 🗂️ Dataset

The project uses the **MVTec Anomaly Detection (MVTec AD)** dataset.

- Contains industrial product images.
- Includes normal and defective samples.
- Used for training and evaluating anomaly detection models.
- Current implementation focuses on the `bottle` category.

## ⚙️ Methodology

1. **Dataset Loading:** Load the MVTec AD dataset.
2. **Preprocessing:** Prepare images for model input.
3. **Feature Extraction:** Extract deep features using Wide ResNet50-2.
4. **Model Training:** Train PatchCore using defect-free images.
5. **Anomaly Detection:** Identify abnormal patterns in test images.
6. **Visualization:** Generate anomaly scores and heatmaps.
7. **Evaluation:** Analyze model performance on test samples.

## 🏗️ Model Architecture

**PatchCore – Anomaly Detection**

- Backbone: Wide ResNet50-2
- Feature Layers: Layer 2 and Layer 3
- Coreset Sampling Ratio: 0.1
- Number of Nearest Neighbors: 9
- Training Batch Size: 4

## 📁 Project Structure

```text
Visual-Defect-Detection/
│
├── src/
│   ├── datasets/
│   ├── models/
│   └── main.py
│
├── .gitignore
└── README.md
```

*Note: Update the structure above to match the actual files in your repository.*

## 🚀 Installation and Execution

### 1. Clone the Repository

```bash
git clone https://github.com/tammanamanasa/Visual-Defect-Detection.git
cd Visual-Defect-Detection
```

### 2. Create a Virtual Environment

```bash
python -m venv .venv
```

### 3. Activate Environment

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install Dependencies

```bash
pip install torch torchvision anomalib
```

### 5. Run the Project

Run the main Python script from the project directory using PyCharm or the terminal.

*Note: Update the execution command according to your actual entry-point file.*

## 📊 Expected Outputs

- Image-level anomaly scores.
- Pixel-level anomaly maps.
- Heatmap visualizations.
- Identification of defective regions.

## 🌟 Applications

- Manufacturing quality control.
- Industrial surface inspection.
- Automated defect detection.
- Product quality assurance.
- Smart manufacturing systems.

## 🔮 Future Enhancements

- Support for additional MVTec AD categories.
- Integration of multiple anomaly detection models.
- Real-time camera-based defect inspection.
- Improved visualization dashboard.
- Deployment as an industrial inspection application.

## 👩‍💻 Project Information

**Project:** Visual Defect Detection for Manufacturing Quality Control

**Model:** PatchCore

**Dataset:** MVTec AD

**Development Environment:** PyCharm

**GitHub:** [Tammana Manasa](https://github.com/tammanamanasa)

---

⭐ If you find this project interesting, consider starring the repository!
