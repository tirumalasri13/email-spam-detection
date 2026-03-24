# 🛡️ Advanced Email Spam Detection System (Python)

A production-grade **Natural Language Processing (NLP)** pipeline built for high-accuracy email classification. This project demonstrates how modular machine learning architectures can be applied to solve real-world cybersecurity challenges.

---

## 🚀 Features
- Achieves ~95% accuracy using Linear SVM
- End-to-end NLP pipeline (preprocessing → vectorization → classification)
- TF-IDF feature extraction for text analysis
- Real-time spam prediction via CLI interface
- Modular and scalable architecture

---

### 🛠️ Technologies Used

* **Language:** Python 🐍
* **Libraries:** Scikit-learn, Pandas, NumPy
* **Model Persistence:** Joblib (Serialization)
* **Algorithm:** Support Vector Machine (SVM)

---

### 📚 Data Structures & Algorithms Used

* **Feature Union:** A parallel processing structure to merge different feature sets.
* **TF-IDF Vectorization:** Numerical representation of text based on word importance.
* **Custom Transformers:** Object-oriented classes for metadata extraction.
* **Linear Kernel SVM:** Optimization algorithm used for high-dimensional text classification.

---

## 📂 Project Structure

Email-spam-detection/
│── src/              # ML pipeline & prediction logic
│── data/             # Dataset (emails.csv)
│── assets/           # Images/screenshots
│── interface.py      # User interface
│── requirements.txt  # Dependencies
│── README.md         # Documentation

---

### 🚀 How to Run

1.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

2.  **Train the Model:**
    ```bash
    python -m src.pipeline
    ```

3.  **Run the Predictor:**
    ```bash
    python -m src.predict
    ```

⚠️ **Note:** Ensure your `data/emails.csv` is in place before running the training pipeline.

---

### 🖼️ Screenshots

#### 📊 Model Performance
![Accuracy Result](assets/accuracy.png.png)

#### 🛡️ Real-time Spam Detection
![Test Result](assets/test.png.png)

---

### 👥 Authors

* **Name:** Tirumala Sri Ampolu
* **University:** Lovely Professional University (LPU)
* **Email:** tirumalasriampolu@gmail.com
* **LinkedIn:** https://www.linkedin.com/in/ampolu-tirumala-sri/

---

> This project demonstrates how advanced NLP concepts and Scikit-learn pipelines can be applied to build a robust, production-ready security application.
