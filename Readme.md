# 🧬 CORD-19 Data Explorer

This project analyzes the CORD-19 research metadata to uncover insights about COVID-19 publications and presents them through an interactive Streamlit app.

## 📊 Project Structure

CORD19_Project/
│
├── data/
│ ├── metadata.csv # Raw dataset
│ └── cleaned_metadata.csv # Cleaned dataset after preprocessing
│
├── notebooks/
│ └── analysis.ipynb # Jupyter notebook for exploration and cleaning
│
├── app.py # Streamlit app for visualization
│
├── requirements.txt # Project dependencies
│
└── README.md # Documentation

---

## 🚀 Getting Started

### 1️⃣ Clone or Download the Repository

```bash
git clone https://github.com/yourusername/CORD19_Project.git
cd CORD19_Project


Or simply download the ZIP file and extract it.

2️⃣ Install Dependencies

Make sure you have Python 3.8+ installed.
Then create a virtual environment (optional but recommended):

python -m venv venv
venv\Scripts\activate       # On Windows
# source venv/bin/activate  # On Mac/Linux


Then install required libraries:

pip install -r requirements.txt

3️⃣ Prepare the Data

Place your metadata.csv file inside the /data folder.

Open the notebook:

jupyter notebook notebooks/analysis.ipynb


Run all the cells to clean and prepare the data.
This will generate a file named cleaned_metadata.csv inside /data.

4️⃣ Run the Streamlit App

Once your data is ready, launch the app:

streamlit run app.py


This will open an interactive web app in your browser at:
👉 http://localhost:8501

📊 Features

✅ Load and clean the CORD-19 dataset
✅ Visualize the number of publications per year
✅ View top journals publishing COVID-19 research
✅ Filter data interactively by year
✅ Explore a sample of cleaned publication records

🧠 Technologies Used

Python

Pandas – Data analysis and cleaning

Matplotlib / Seaborn – Data visualization

Streamlit – Interactive dashboard

Jupyter Notebook – Exploratory analysis

📈 Example Visualizations

Bar chart of publications by year

Top 10 journals contributing to COVID-19 research

Data sample table with publication title and date

🧑‍💻 Author

Your Name
Information and Media Studies Student, Bayero University Kano
📍 Ungwan Shanu, Nigeria

📝 License

This project is open-source and free to use for educational purposes.


---

Would you like me to include **screenshots placeholders** (like where you can later add images of your dashboard and plots)?
That makes your README more attractive when you upload it to GitHub.
```
