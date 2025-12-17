SHL GenAI Assessment Recommendation Engine
Overview

This project is a GenAI-based assessment recommendation system built for the SHL Research Intern assignment.

The system takes a job description as input and recommends the most suitable SHL assessments, along with a clear explanation of why each assessment is recommended.

=> What This Project Does:

Recruiters often need help deciding:
- Which assessments match a specific job role
- Why a particular assessment is relevant

This system solves that by:
- Understanding the job description
- Matching it with assessment skills
- Explaining the recommendation in simple language

Main Features
- Uses semantic understanding instead of keyword matching
- Implements a Retrieval-Augmented Generation (RAG) approach
- Generates human-readable explanations
- Works even without an OpenAI API key
- Clean and modular Python code

How the System Works (Simple Explanation)
1.Assessment Data
- Assessments are stored in a JSON file
- Each assessment includes name, skills, and test type
2.Text Embeddings
- Both job descriptions and assessments are converted into vectors
- This helps the system understand meaning, not just words
3.Similarity Search
- FAISS is used to find assessments most similar to the job description
4.Reason Generation
- If an OpenAI API key is available, GenAI generates an explanation
- If not, the system provides a reliable fallback explanation
- The system never crashes due to missing API keys
5.The system accepts job-related textual input. Job links or structured role information can be converted into text and provided to the recommendation engine.

Project Structure
shl-genai-assessment-recommender/
│
├── data/
│   └── shl_catalog.json      # Assessment information
│
├── rag/
│   ├── embedder.py           # Creates embeddings and FAISS index
│   ├── genai_reasoner.py     # Generates explanations
│   ├── recommender.py        # Recommendation logic
│   ├── test_embeddings.py   # Tests embedding creation
│   └── test_recommender.py  # Tests full recommendation flow
│
├── venv/
└── README.md

How to Run the Project
1. Create and activate virtual environment
python -m venv venv
venv\Scripts\activate

2. Install required libraries
pip install sentence-transformers faiss-cpu openai

3. Test embedding creation
cd rag
python test_embeddings.py

4. Run the recommendation engine
python test_recommender.py

Example Output
Recommended Assessments:

- Java Programming Test (Knowledge)
  Skills: Java, OOP, Data Structures
  Reason: This assessment evaluates the key technical skills required for the role.

- Python Programming Test (Knowledge)
  Skills: Python, Logic, Problem Solving
  Reason: This assessment helps measure problem-solving and scripting ability.
