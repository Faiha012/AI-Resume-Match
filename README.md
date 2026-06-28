# 📄 ResumeMatch AI

A smart resume screening application that analyzes how well a resume matches a job description using Natural Language Processing (NLP).

## 🚀 Features

* Upload resumes in PDF format
* Extract text from resumes automatically
* Compare resumes with job descriptions
* Calculate a weighted resume-job compatibility score by  combining TF-IDF text similarity with technical skill matching.
* Identify matched technical skills
* Highlight missing skills required for the job
* Interactive web interface built with Streamlit

## 🛠️ Tech Stack

* Python
* Streamlit
* Scikit-learn
* Pandas
* PDFPlumber
* NLTK

## 📂 Project Structure

```text
ResumeMatch-AI/
│
├── app.py
├── utils.py
├── requirements.txt
├── README.md
├── .gitignore
│
├── assets/
│   ├── homepage.png
│   └── result.png
│
└── sample_data/
    ├── sample_resume.pdf
    └── sample_job_description.txt
```

## ⚙️ Installation

Clone the repository:

```bash
git clone https://github.com/your-username/ResumeMatch-AI.git
```

Navigate to the project:

```bash
cd ResumeMatch-AI
```

Install the required packages:

```bash
pip install -r requirements.txt
```

Run the application:

```bash
streamlit run app.py
```

## 📸 Screenshots

### Home Page

![Home Page](assets/homepage.png)

### Resume Analysis Result

![Resume Analysis](assets/result.png)

## 📈 Future Improvements

* Support DOCX resumes
* Advanced skill extraction using spaCy
* Semantic similarity using Sentence Transformers
* Resume improvement suggestions
* ATS-style scoring dashboard
* Deploy the application online


### Author

Faiha Fathima M.R.

GitHub: https://github.com/Faiha012
LinkedIn: https://www.linkedin.com/in/faiha5345225a
License

This project is developed for educational and portfolio purposes.
