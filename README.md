# AI Algorithm Daily Report Generation System

## Project Overview

This project is an AI algorithm education system based on open-source large language models that automatically generates daily algorithm reports and sends them to specified email addresses.

## Core Features

1. **Algorithm Knowledge Base**: Curated collection of the most typical and cutting-edge machine learning algorithms
2. **LLM Integration**: Support for multiple open-source large language models (OpenAI, Ollama, LocalAI, etc.)
3. **Automated Report Generation**: Daily automatic generation of reports in "Origin → Current Development → Principle Explanation → Minimal Code Example" format
4. **Email Delivery**: Automatic sending of reports to specified email addresses

## Supported Algorithms

### Basic Algorithms
- Linear Regression
- Logistic Regression
- Decision Tree
- Support Vector Machine (SVM)
- K-Nearest Neighbors (KNN)

### Deep Learning Algorithms
- Convolutional Neural Network (CNN)
- Recurrent Neural Network (RNN)
- Long Short-Term Memory (LSTM)
- Transformer
- Generative Adversarial Network (GAN)
- Variational Autoencoder (VAE)

### Cutting-Edge Algorithms
- BERT
- GPT Series
- Diffusion Models
- CLIP
- LoRA
- Prompt Engineering

## Quick Start

### 1. Install Dependencies

```bash
pip install -r requirements.txt
```

### 2. Configure Environment Variables

Copy `.env.example` to `.env` and fill in the following configuration:

```env
# LLM Configuration
LLM_PROVIDER=openai  # or ollama, localai
OPENAI_API_KEY=your_api_key
OPENAI_BASE_URL=https://api.openai.com/v1
MODEL_NAME=gpt-3.5-turbo

# Email Configuration
SMTP_SERVER=smtp.gmail.com
SMTP_PORT=587
EMAIL_USERNAME=your_email@gmail.com
EMAIL_PASSWORD=your_app_password
RECIPIENT_EMAIL=recipient@example.com

# Scheduler Configuration
SCHEDULE_TIME=09:00  # Daily sending time
```

### 3. Run the Program

```bash
# Run once manually
python main.py --once

# Start scheduled service
python main.py

# View help
python main.py --help
```

## Project Structure

```
ai-algorithm-reporter/
├── main.py              # Main program entry point
├── config.py            # Configuration file
├── requirements.txt     # Dependencies list
├── .env.example         # Environment variables example
├── README.md           # Project documentation
├── src/
│   ├── __init__.py
│   ├── algorithm_knowledge.py    # Algorithm knowledge base
│   ├── llm_client.py             # LLM client
│   ├── report_generator.py       # Report generator
│   ├── email_sender.py           # Email sender
│   └── scheduler.py              # Scheduled task scheduler
└── reports/             # Directory for generated reports
```

## Usage

### Command Line Arguments

```bash
python main.py [OPTIONS]

Options:
  --once          Run once only, no scheduled execution
  --test          Send test email
  --algorithm     Run with specified algorithm name
  --list          List all supported algorithms
  --config        Check configuration file
  --help          Show help information
```

### API Usage

```python
from src.algorithm_knowledge import AlgorithmKnowledge
from src.llm_client import LLMClient
from src.report_generator import ReportGenerator
from src.email_sender import EmailSender

# Initialize components
knowledge = AlgorithmKnowledge()
llm_client = LLMClient()
generator = ReportGenerator(knowledge, llm_client)
email_sender = EmailSender()

# Generate report for specific algorithm
report = generator.generate_report("Transformer")

# Send email
email_sender.send_report("Transformer", report)
```

## Configuration Guide

### LLM Provider Configuration

#### OpenAI
```env
LLM_PROVIDER=openai
OPENAI_API_KEY=sk-xxx
MODEL_NAME=gpt-3.5-turbo
```

#### Ollama (Local Model)
```env
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434
MODEL_NAME=llama2
```

#### LocalAI
```env
LLM_PROVIDER=localai
LOCALAI_BASE_URL=http://localhost:8080
MODEL_NAME=llama2-7b
```

### Email Configuration

Supports Gmail, QQ Mail, corporate email servers, and other SMTP servers.

## Custom Algorithms

Add new algorithms to the `ALGORITHMS` list in `src/algorithm_knowledge.py`:

```python
{
    "name": "New Algorithm Name",
    "category": "category_name",
    "keywords": ["keyword1", "keyword2"],
    "difficulty": "intermediate",  # beginner/intermediate/advanced
    "description": "Brief algorithm description"
}
```

## Contributing

Contributions of new algorithms or improvements to existing features are welcome!
