# Smart Manufacturing Predictive Maintenance Dataset Generator

[![Python](https://img.shields.io/badge/Python-3.9%2B-blue.svg)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)
[![Kaggle Dataset](https://img.shields.io/badge/Kaggle-Dataset-20BEFF.svg)](https://www.kaggle.com/datasets/mobeenfatimah/smart-factory-predictive-maintenance-dataset)

A physics-informed synthetic data generator and end-to-end machine learning pipeline designed for **Industry 4.0 Predictive Maintenance**.

This repository generates realistic, high-dimensional Industrial IoT (IIoT) sensor telemetry, equipment degradation trajectories, and maintenance logs across **5,000 industrial machines**, producing **100,000 time-sequenced records with 72 features**.

---

## Dataset Overview

| Metric | Description |
|---|---|
| Total Records | 100,000 monitoring snapshots |
| Unique Machines | 5,000 industrial assets |
| Sequential Checkpoints | 20 per machine |
| Feature Count | 72 columns |
| Missing Values | 0 |
| Duplicate Rows | 0 |
| Timestamp Ordering | Strictly chronological per machine |

The 72 features cover machine metadata, core and sub-component sensors, operational load, environmental conditions, maintenance logs, anomaly scores, and five target variables.

### Physical Propagation Architecture

Rather than generating isolated random variables, telemetry values follow interconnected physical degradation pathways:

```text
Machine Age & Operational Load
              |
              v
       Component Wear
              |
              v
      Sensor Deviations
              |
              v
        Health Decay
              |
              v
     Failure Risk / RUL Drop
```

This physics-informed architecture introduces interconnected relationships between machine operating conditions, component degradation, sensor behavior, and failure risk.
---

## Repository Structure

```text
Smart-manufacturing-predictive-maintenance-Dataset-Generator/
│
├── data/
│   └── sample_data.csv
│
├── notebooks/
│   └── predictive_maintenance_pipeline.ipynb
│
├── .gitignore
├── LICENSE
├── README.md
├── requirements.txt
├── script.py
└── validate.py
```

### File Descriptions

| File / Directory | Description |
|---|---|
| `data/sample_data.csv` | 100-row sample preview of the generated dataset |
| `notebooks/predictive_maintenance_pipeline.ipynb` | End-to-end exploratory data analysis and ML benchmarking notebook |
| `.gitignore` | Excludes large CSV files and cache files |
| `LICENSE` | MIT License |
| `README.md` | Project documentation |
| `requirements.txt` | Required Python dependencies |
| `script.py` | Main script for generating the 100,000-row dataset |
| `validate.py` | Automated data integrity and domain validation suite |

---

## Quick Start

### 1. Clone the Repository

```bash
git clone https://github.com/MobeenFatimaa/Smart-manufacturing-predictive-maintenance-Dataset-Generator.git

cd Smart-manufacturing-predictive-maintenance-Dataset-Generator
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Generate the Dataset

Run `script.py` to generate the complete 100,000-row synthetic dataset.

```bash
python script.py
```

The generated CSV file will be:

```text
ai_smart_manufacturing_predictive_maintenance.csv
```

### 4. Validate Data Integrity and Physics Rules

Run the automated validation suite:

```bash
python validate.py
```

The validation script checks:

- Schema compliance and expected feature structure.
- Missing values and duplicate records.
- Chronological timestamp ordering.
- Sensor and operational range boundaries.
- Target variable consistency and correlations.
- Domain-specific physical relationships.

---

## Supported Machine Learning Tasks

The dataset supports multiple predictive maintenance and industrial analytics applications.

| ML Task | Target Column | Description |
|---|---|---|
| Binary Classification | `machine_failure` | Predict imminent machine failure (`0` = Healthy, approximately 90%; `1` = Failure, approximately 10%). |
| Multiclass Classification | `failure_type` | Diagnose failure causes, including Bearing, Motor, Overheating, Electrical, Pressure, and Mechanical. |
| Regression (RUL) | `remaining_useful_life_hours` | Estimate the remaining operating hours before machine failure. |
| Regression (Health) | `machine_health_score` | Predict a continuous machine health index ranging from 0 to 100. |
| Risk Prioritization | `maintenance_priority` | Classify maintenance urgency into Low, Medium, High, and Critical levels. |

---

## Public Dataset

The complete pre-generated dataset is publicly available on Kaggle.

**Download:** [Smart Factory Predictive Maintenance Dataset](https://www.kaggle.com/datasets/mobeenfatimah/smart-factory-predictive-maintenance-dataset)

---

## Technologies Used

- **Python** – Synthetic data generation and ML pipeline development.
- **Pandas / NumPy** – Data manipulation and numerical computations.
- **Machine Learning** – Classification, regression, and predictive analytics.
- **Industrial IoT (IIoT)** – Sensor telemetry and equipment monitoring.
- **Physics-Informed Modeling** – Causal degradation and sensor behavior simulation.
- **Jupyter Notebook** – Exploratory data analysis and model benchmarking.

---

## License

This project is licensed under the **MIT License**. See the [LICENSE](LICENSE) file for details.
