# Aetheria AI - Next-Gen Intelligence Ecosystem

**Aetheria AI** is a premium, web-based chatbot platform that bridges classical machine learning and modern generative AI. It features a dual-model architecture, allowing users to switch between a task-oriented **Sequential (Scikit-learn)** engine and a creative **Transformer (GPT-2)** engine.

## ✨ Features

- **Dual-Model Engine**: Toggle between precision-based responses and generative creativity.
- **Glassmorphic UI**: A stunning, modern interface with fluid animations and responsive design.
- **Unified Backend**: Powered by Flask, ensuring seamless communication between models and user interface.
- **Automated Preprocessing**: Integrated NLTK pipeline for clean, efficient natural language understanding.

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- Node.js (Optional, for advanced development)

### Installation

1. **Clone the repository**:
   ```bash
   git clone https://github.com/A7med580/Aetheria-AI-.git
   cd Aetheria-AI-
   ```

2. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Train the local model** (Optional, if `.pkl` is not included):
   ```bash
   python train_light.py
   ```

### Running the App

1. **Start the backend server**:
   ```bash
   python app.py
   ```

2. **Open the interface**:
   Simply open `index.html` in your browser, or access the Flask server directly at `http://localhost:5001` (if configured to serve static files).

## 🛠 Tech Stack

- **Frontend**: Vanilla HTML5, CSS3 (Glassmorphism), JavaScript (ES6+).
- **Backend**: Python, Flask, Flask-CORS.
- **AI/ML**: Scikit-learn, Transformers (HuggingFace), NLTK, PyTorch.

## 📜 License

Distributed under the MIT License. See `LICENSE` for more information.

---
Built with ❤️ by [Mohamed Ali](https://github.com/mohamedali)
