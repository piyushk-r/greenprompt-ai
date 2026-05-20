# GreenPrompt AI 🌱

Enterprise AI Sustainability & Carbon Observability Platform

GreenPrompt AI helps monitor, analyze, and optimize the environmental impact of AI workloads using LLM observability, carbon estimation, production logging, and RAG-powered analytics.

---

## 🚀 Features

- 🤖 Multi-LLM Support
  - Ollama Local Models
  - Gemma 3 12B
  - Llama 3
  - Mistral

- 🌍 AI Carbon Emission Tracking
  - Estimate CO2 emissions per request
  - GPU power consumption monitoring
  - Regional grid intensity analysis

- 📊 Production AI Observability
  - Prompt logging
  - Token usage tracking
  - Latency monitoring
  - Model usage analytics

- 🧠 RAG-Powered Similar Prompt Search
  - ChromaDB vector storage
  - Semantic prompt similarity search
  - Historical AI interaction retrieval

- 🌱 Optimization Recommendations
  - Model efficiency suggestions
  - Carbon reduction strategies
  - Prompt optimization insights

- 📈 Dashboard Analytics
  - Token usage visualization
  - Carbon emission charts
  - Region-wise AI usage analysis

---

## 🛠️ Tech Stack

- Python
- Streamlit
- LangChain
- Ollama
- ChromaDB
- Pandas
- Local LLMs

---

## 📂 Project Structure

```bash
green-prompt-ai/
│
├── src/
│   ├── agents/
│   │   ├── carbon_agent.py
│   │   ├── optimization_agent.py
│   │   └── summary_agent.py
│   │
│   ├── utils/
│   │   ├── llm_config.py
│   │   ├── chroma_logger.py
│   │   ├── logger.py
│   │   ├── carbon_api.py
│   │   └── rag_pipeline.py
│   │
│   ├── data/
│   │   ├── datasets/
│   │   └── logs/
│   │
│   ├── prompts/
│   │   └── system_prompt.txt
│   │
│   ├── app.py
│   └── requirements.txt
│
└── README.md
```

---

## ⚙️ Installation

### 1. Clone Repository

```bash
git clone https://github.com/yourusername/green-prompt-ai.git
cd green-prompt-ai
```

### 2. Create Virtual Environment

```bash
python -m venv venv
```

Activate venv:

#### Windows

```bash
venv\Scripts\activate
```

#### Linux / Mac

```bash
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r src/requirements.txt
```

---

## 🦙 Setup Ollama

Install Ollama from:

https://ollama.com

Pull model:

```bash
ollama pull gemma3:12b
```

Run model:

```bash
ollama run gemma3:12b
```

---

## ▶️ Run Application

```bash
streamlit run src/app.py
```

Application will run on:

```bash
http://localhost:8501
```

---

## 🌍 Sustainability Metrics

GreenPrompt AI estimates:

- Carbon emissions (gCO2e)
- GPU power usage
- Regional carbon intensity
- AI response latency
- Token consumption

---

## 📊 Analytics Dashboard

The platform provides:

- AI usage trends
- Carbon emission charts
- Token usage analysis
- Model distribution analytics
- Region-wise usage tracking

---

## 🔍 RAG Similarity Search

Using ChromaDB vector embeddings:

- Stores historical prompts
- Finds semantically similar requests
- Improves observability and analysis

---

## 🌱 Future Improvements

- Real GPU telemetry integration
- Kubernetes AI workload monitoring
- OpenTelemetry integration
- MLflow experiment tracking
- Multi-user enterprise dashboard
- Cost optimization engine
- Real-time carbon APIs

---

## 👨‍💻 Author

Developed by Piyush Kumar

Backend Developer | AI Engineering Enthusiast

Skills:

- Java
- Spring Boot
- LangChain
- RAG Systems
- Vector Search
- AI Observability

---

## 📄 License

This project is licensed under the MIT License.

