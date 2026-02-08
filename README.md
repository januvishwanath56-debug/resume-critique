# AI Resume Critiquer

An AI-powered Streamlit web application that analyzes resumes and provides structured, actionable feedback to improve clarity, skills presentation, and overall impact.  
Users can upload a resume (PDF or TXT) and optionally specify a target job role to receive tailored suggestions.

---

## Features
- Upload **PDF or TXT** resumes  
- Optional **job role targeting**  
- AI-generated structured feedback  
- Clean and simple **Streamlit UI**  
- Uses **OpenRouter / OpenAI-compatible API**  
- Fast local execution  

---

## Tech Stack
- **Python**
- **Streamlit**
- **PyPDF2**
- **OpenAI Python SDK**
- **python-dotenv**

---

## Project Structure
resume-critique/
│
├── main.py
├── requirements.txt
├── README.md
├── .gitignore
└── screenshot.png (optional)

---

## Installation

### 1. Clone Repository
git clone https://github.com/yourusername/resume-critique.git  
cd resume-critique

### 2. Create Virtual Environment (Recommended)
Windows:  
python -m venv .venv  
.venv\Scripts\activate  

Mac/Linux:  
python3 -m venv .venv  
source .venv/bin/activate  

### 3. Install Dependencies
pip install -r requirements.txt

---

## Environment Variables
Create a `.env` file in the root directory:

OPENAI_API_KEY=your_openrouter_or_openai_key_here

**Important:** Never push `.env` to GitHub. It should be listed in `.gitignore`.

---

## Running the App
streamlit run main.py

Then open the local URL shown in the terminal (usually http://localhost:8501).

---

## Usage
1. Upload your resume (**PDF or TXT**)  
2. Enter an optional **target job role**  
3. Click **Analyze Resume**  
4. View structured AI feedback and improvement suggestions  

---

## Sample Output
## Sample Output

![App Screenshot](screenshot.png)

![App Screenshot 2](screenshot2.png)


---

## Future Improvements
- DOCX resume support  
- Downloadable feedback (PDF/Doc)  
- Multiple AI model selection  
- UI themes & animations  
- Keyword matching with job descriptions  

---

## Security Notes
- API keys are stored locally using `.env`  
- `.env` and `.venv` are excluded via `.gitignore`  
- No user data is permanently stored  

---

## Contributing
Pull requests are welcome.  
For major changes, please open an issue first to discuss what you would like to change.

---

## License
This project is open-source and available under the **MIT License**.

---

## Author
**Janu V**  
Aspiring Software Engineer | AI & Web Development Enthusiast
