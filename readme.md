# 🧠 AI-Based DDR Report Generation System

## 📌 Overview

This project implements an **AI-powered system** that converts raw **Inspection Reports** and **Thermal Reports** into a structured, client-ready **Detailed Diagnostic Report (DDR)**.

The system focuses on **information extraction, logical merging, and structured report generation**, ensuring clarity, reliability, and real-world usability.

---

## 🎯 Objective

To design an AI workflow that:

* Extracts key observations from multiple documents
* Combines them logically
* Avoids duplication
* Handles missing or conflicting information
* Generates a professional DDR report

---

## 🚀 Features

* 📄 Multi-document processing (Inspection + Thermal reports)
* 🧠 Intelligent data merging and reasoning
* ⚠️ Conflict detection and handling
* ❗ Missing data handling (“Not Available”)
* 📊 Structured DDR output generation
* 🖼️ Image mapping with relevant observations

---

## ⚙️ How It Works

### 1️⃣ Input Processing

* Reads inspection and thermal documents
* Extracts textual and visual data

### 2️⃣ Information Extraction

* Identifies:

  * Defects
  * Temperature anomalies
  * Affected areas

### 3️⃣ Data Merging Logic

* Combines both reports intelligently
* Removes duplicate observations
* Preserves all critical findings

### 4️⃣ Reasoning Layer

* Determines probable root causes
* Assigns severity levels
* Links thermal + inspection insights

### 5️⃣ Report Generation

Produces a structured **DDR report** with:

1. Property Issue Summary
2. Area-wise Observations
3. Probable Root Cause
4. Severity Assessment
5. Recommended Actions
6. Additional Notes
7. Missing / Unclear Information

---

## 📊 Output Example

The system generates a **client-friendly report** with:

* Clear headings
* Structured observations
* Logical explanations
* Supporting images (if available)

---

## ⚠️ Important Rules Followed

* ❌ No invented data
* ⚠️ Conflicts are explicitly mentioned
* ❗ Missing info → “Not Available”
* 🧾 Simple, client-friendly language

---

## 🛠️ Tech Stack

* Python
* Text processing / parsing logic
* AI/NLP techniques for structuring
* Optional: OpenCV / document parsing tools

---

## 📂 Project Structure

```id="ddrproj"
DDR-Report-System/
│
├── main.py
├── parser.py
├── extractor.py
├── merger.py
├── report_generator.py
├── utils/
│   └── helpers.py
└── requirements.txt
```

---

## ▶️ How to Run

```id="runproj"
pip install -r requirements.txt
python main.py
```

---

## 📸 Demo

(Add Loom video link here)

---

## 🚧 Limitations

* Performance depends on input document quality
* Complex layouts may reduce extraction accuracy
* Image extraction can be improved

---

## 🚀 Future Improvements

* Advanced NLP models for better reasoning
* Support for multiple file formats
* Automated batch processing
* Enhanced image-to-insight mapping

---

## 👨‍💻 Author

**Ayush Kumar**

---

## 📜 License

This project is developed for academic evaluation purposes.
