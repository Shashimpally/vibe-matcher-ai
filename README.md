# 🎯 Vibe Matcher AI — Nexora Internship Project

> A mini AI-powered recommendation system that matches user "vibes" (like *urban chic* or *cozy winter*) to fashion products using **OpenAI embeddings** and **cosine similarity**.

---

## 🧠 Why AI at Nexora

AI at Nexora empowers creativity and personalization in fashion through intelligent systems.  
The **Vibe Matcher** prototype connects human emotion and aesthetic intent to product discovery — transforming simple vibe descriptions into curated, meaningful fashion recommendations.

---

## 🚀 Overview

This project demonstrates a **semantic search system** that:
1. Embeds product descriptions using **OpenAI’s `text-embedding-ada-002` model**.  
2. Embeds a user's vibe query into the same vector space.  
3. Calculates **cosine similarity** between query and product embeddings.  
4. Returns the **Top-3 fashion products** that best match the vibe.

---

## 🧱 Features

- 🤖 AI-based text embedding search  
- 📈 Cosine similarity-based ranking  
- ⏱️ Query latency measurement and visualization  
- 🧩 Modular Python structure for scalability  
- 🪞 Reflection and evaluation metrics  

---

## 🗂️ Folder Structure

vibe-matcher-ai/
│
├── src/
│ ├── data_prep.py # Create mock product dataset
│ ├── embedding_utils.py # Generate text embeddings using OpenAI
│ ├── vibe_matcher.py # Compute cosine similarity for recommendations
│ ├── evaluation.py # Evaluate and plot query latency
│ └── reflection.py # Reflection and summary
│
├── notebook/
│ └── vibe_matcher_notebook.ipynb # Main project notebook
│
├── outputs/ # Stores results and latency plots
├── docs/
│ └── screenshots/ # Screenshot images for documentation
│
└── README.md


---

## ⚙️ Installation

### 1️⃣ Clone the Repository
```bash
git clone https://github.com/<your-username>/vibe-matcher-ai.git
cd vibe-matcher-ai

2️⃣ Create a Virtual Environment
python -m venv .venv
.\.venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt
4️⃣ Run the Notebook

Open the project in VS Code → Jupyter Notebook and execute all cells in:
notebook/vibe_matcher_notebook.ipynb
When prompted, enter your OpenAI API key (kept secure, not stored in code).

💻 Usage
Open the notebook: notebook/vibe_matcher_notebook.ipynb

Run all cells sequentially.

Enter your OpenAI API key when prompted.

Observe:

Top-3 fashion product matches for each vibe query

Cosine similarity scores

Latency performance graph

Reflection notes

🧩 Example Output
markdown
🔍 Query: energetic urban chic
---------------------------------------
1. Street Hoodie    → 0.93
2. Denim Jacket     → 0.86
3. Sporty Sneakers  → 0.79

🧮 How It Works
Step	Description
1️⃣ Data Prep	Create mock dataset of fashion items using Pandas
2️⃣ Embeddings	Generate text embeddings using OpenAI model
3️⃣ Vector Search	Compare query and product vectors with cosine similarity
4️⃣ Ranking	Sort and return top-3 similar items
5️⃣ Evaluation	Measure latency and evaluate performance

🪞 Reflection
Integrated OpenAI embeddings for semantic understanding.

Used cosine similarity to measure vibe alignment between descriptions.

Could integrate Pinecone or FAISS for large-scale vector search.

Future scope includes image embeddings for multi-modal matching.

Dataset expansion can improve model robustness and precision.

🏁 Conclusion
The Vibe Matcher AI system successfully demonstrates how AI can connect human “vibes” to fashion recommendations through semantic understanding.
This approach showcases the future of AI-powered personalization in retail and style discovery.

👤 Author
Shashi Kumar
💼 AI Intern Candidate — Nexora
📧 Email: (shashimpally02@gmail.com)

🔗 GitHub: https://github.com/<shashimpally>/vibe-matcher-ai
