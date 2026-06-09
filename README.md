# Spacez-Review-Intelligence
# 🏡 Spacez Review Intelligence

An AI-powered review analytics platform built using Streamlit that transforms guest reviews from Airbnb, Booking.com, and Google Reviews into actionable insights for Operations, Business, and Caretaker teams.

---

## 📌 Problem Statement

Spacez receives reviews across multiple booking platforms. These reviews are scattered, making it difficult to:

- Identify recurring operational issues
- Measure property performance
- Track caretaker-related feedback
- Prioritize improvements
- Generate actionable insights at scale

This project consolidates and analyzes reviews to help stakeholders make data-driven decisions.

---

## 🎯 Project Objective

Build an AI-powered review intelligence system that:

- Aggregates reviews from multiple platforms
- Normalizes rating scales
- Performs sentiment analysis
- Detects recurring themes and issues
- Generates stakeholder-specific insights
- Provides actionable recommendations

---

## 👥 Stakeholders

### ⚙️ Operations Team

Receives:

- Recurring issue reports
- Maintenance alerts
- Housekeeping concerns
- Check-in process issues

Actions:

- Improve operational efficiency
- Reduce recurring complaints
- Enhance guest experience

---

### 📈 Business Team

Receives:

- Property performance rankings
- Rating trends
- Reputation insights

Actions:

- Identify top-performing properties
- Prioritize investments
- Monitor portfolio performance

---

### 👨‍💼 Caretakers

Receives:

- Communication feedback
- Check-in experience insights
- Responsiveness evaluation

Actions:

- Improve guest interactions
- Resolve controllable hospitality issues

---

## ⚠️ Key Product Insight

One important finding from the analysis is that caretakers should **not** be evaluated using all review complaints.

Examples of non-controllable issues:

- WiFi failures
- Road conditions
- Property infrastructure
- Misleading listing photos
- Building policies

Caretakers should only be measured on factors they can directly influence:

- Communication
- Responsiveness
- Check-in experience

This creates a fair and actionable performance evaluation system.

---

## 🚀 Features

### 📊 Executive Dashboard

- Total Reviews
- Average Rating
- Positive Reviews
- Neutral Reviews
- Negative Reviews

---

### 😊 Sentiment Analysis

Automatically classifies reviews into:

- Positive
- Neutral
- Negative

---

### 🔍 Theme Detection

Identifies recurring themes such as:

- Pool Cleanliness
- Heating Issues
- Housekeeping
- Communication
- WiFi
- Food
- Amenities
- Check-in Delays

---

### ⚙️ Operations Intelligence

Detects:

- Recurring complaints
- High-priority issues
- Operational bottlenecks

Provides:

- AI-generated recommendations
- Priority classification

---

### 📈 Business Intelligence

Shows:

- Property rankings
- Average ratings by property
- Best-performing property
- Lowest-performing property

---

### 👨‍💼 Caretaker Analysis

Separates:

✅ Controllable Issues

- Communication
- Check-in Experience

❌ Non-Controllable Issues

- WiFi
- Road Access
- Infrastructure
- Listing Accuracy

---

## 🛠 Tech Stack

- Python
- Streamlit
- Pandas
- Plotly
- TextBlob
- OpenPyXL

---

## 📂 Project Structure

```text
Spacez-Review-Intelligence/
│
├── app.py
├── review_analyzer.py
├── insights.py
├── requirements.txt
├── README.md
└── spacez_reviews_dataset.xlsx
```

---

## 📊 Dataset

The dataset contains:

- Airbnb Reviews
- Booking.com Reviews
- Google Reviews

Key fields:

- Property Name
- Platform
- Rating
- Caretaker Name
- Review Text
- Review Date

### Rating Normalization

Different platforms use different rating scales:

| Platform | Scale |
|----------|--------|
| Airbnb | 5 |
| Google | 5 |
| Booking.com | 10 |

Booking.com ratings are automatically converted to a 5-point scale before analysis.

---

## 🧠 AI Workflow

```text
Review Data
      ↓
Rating Normalization
      ↓
Sentiment Analysis
      ↓
Theme Detection
      ↓
Issue Aggregation
      ↓
Stakeholder Insights
      ↓
Actionable Recommendations
```

---

## ▶️ Installation

Clone the repository:

```bash
git clone <repository-url>
cd Spacez-Review-Intelligence
```

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

---

## 📈 Sample Insights

Example findings:

- Pool cleanliness complaints are recurring.
- Heating issues appear repeatedly in certain properties.
- Check-in delays are associated with specific caretaker processes.
- Housekeeping concerns impact overall ratings.

Recommended actions:

- Increase maintenance inspections.
- Improve housekeeping quality audits.
- Optimize caretaker coordination.
- Strengthen guest communication.

---

## ⚠️ Risks & Limitations

- Theme detection is keyword-based.
- Small datasets may not reflect long-term trends.
- Sentiment analysis may misclassify complex reviews.
- Further validation is needed before using caretaker scores for performance evaluation.

---

## 🔮 Future Improvements

- LLM-powered theme extraction
- Automated review ingestion
- Real-time alerts
- Trend forecasting
- Property benchmarking
- Interactive AI chatbot for stakeholders

---

## 📹 Project Walkthrough

The walkthrough video demonstrates:

- Dataset analysis
- Design decisions
- Dashboard functionality
- AI workflow
- Key findings
- Risks and assumptions

---

## 👩‍💻 Author

**Hasini P**

Data Science Enthusiast | Python Developer | AI & Analytics

GitHub: https://github.com/hasinii12

LinkedIn: https://www.linkedin.com/in/hasini-p-694357261/

---
