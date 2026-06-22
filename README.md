# PredictX AI

## Explainable Predictive Maintenance for Smart Factories

PredictX AI is an intelligent predictive maintenance platform that helps industries monitor machine health, predict failures before they occur, explain the root causes of risk, and provide maintenance recommendations through a Digital Twin dashboard.

---

## Problem Statement

Unexpected machine failures cause:

- Production downtime
- Increased maintenance costs
- Reduced equipment lifespan
- Operational inefficiencies

Traditional maintenance approaches are reactive or schedule-based and often fail to identify issues before breakdowns occur.

---

## Solution

PredictX AI enables proactive maintenance by:

- Monitoring machine health parameters
- Predicting machine failure risk
- Estimating Remaining Useful Life (RUL)
- Providing Explainable AI insights
- Visualizing machine status using a Digital Twin dashboard
- Generating maintenance recommendations

---

## Key Features

### Predictive Maintenance

Analyzes machine operating parameters and calculates failure risk.

### Digital Twin Dashboard

Provides a virtual representation of machine health and operational status.

### Explainable AI

Shows the contribution of different factors such as temperature, vibration, and current to machine failure risk.

### Remaining Useful Life (RUL)

Estimates the remaining operational time before maintenance is required.

### Smart Maintenance Recommendations

Provides actionable maintenance guidance based on machine condition.

---

## Technology Stack

### Frontend

- Streamlit

### Backend

- Python

### Data Processing

- Pandas

### Visualization

- Plotly

---

## System Architecture

Machine Data
↓
Risk Prediction Engine
↓
Failure Risk Analysis
↓
Explainable AI
↓
Digital Twin Dashboard
↓
Maintenance Recommendations

---

## Workflow

1. Machine operational data is loaded into the system.
2. Risk scores are calculated using machine health parameters.
3. Machine status is classified as Healthy, Warning, or Critical.
4. Remaining Useful Life is estimated.
5. Explainable AI identifies key contributing factors.
6. Maintenance recommendations are generated.
7. Results are displayed through the Digital Twin dashboard.

---

## Installation

### Clone Repository

```bash
git clone https://github.com/kruthikashivannagari/PredictX-AI.git
```

### Navigate to Project Directory

```bash
cd PredictX-AI
```

### Install Dependencies

```bash
pip install -r requirements.txt
```

### Run Application

```bash
streamlit run app.py
```

---

## Demo Scenarios

### Normal Factory

All machines operate under normal conditions.

### Warning Scenario

Machines show elevated risk levels and require preventive maintenance.

### Critical Scenario

Machines exhibit high failure risk and require immediate attention.

---

## Future Enhancements

- Real-time IoT sensor integration
- Machine Learning based failure prediction
- SHAP Explainable AI integration
- Cloud deployment
- Multi-factory monitoring
- Mobile application support

---

## Business Impact

- Reduce unplanned downtime
- Lower maintenance costs
- Improve equipment reliability
- Increase operational efficiency
- Enable proactive maintenance strategies

---

## Project Team

Team Name: ignite

InnovateZ 2026 – The Gen Z Challenge
