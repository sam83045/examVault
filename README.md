# ExamVault: On-Premise Dynamic Exam Generator

This project implements a system for converting image-based Multiple-Choice Question (MCQ) papers into a structured, dynamic question bank. It is designed to run entirely on-premise, focusing on utilizing low-VRAM hardware constraints.

## ⚙️ Architecture Overview (Low VRAM Optimized)

The architecture is designed to decouple services for resilience and scalability, heavily relying on highly-quantized models to fit within the typical low-VRAM constraint of consumer hardware.

| Service | Technology | Role | 
 | ----- | ----- | ----- | 
| **Frontend** | React/Vue/Svelte (TBD) | User interface for document upload, exam generation, and viewing. | 
| **Backend API** | FastAPI / Python | Orchestrates the entire pipeline, handles database interactions, and exposes REST endpoints. | 
| **OCR Service** | Tesseract / PaddleOCR | Converts uploaded image documents into raw, unstructured text. | 
| **LLM Inference** | Ollama (Dynamic Model) | Used for two primary tasks: 1) Structuring raw OCR text into JSON, and 2) Paraphrasing questions for unique exam generation. | 
| **Database** | PostgreSQL | Stores structured question data (`OriginalQuestions`, `QuestionTemplates`), and user/exam records. | 

## 🚀 Quick Start Guide

### Prerequisites

You must have the following installed on your host machine:

1. **NVIDIA Drivers and CUDA Toolkit:** Required for GPU access.

2. **Docker** & **Docker Compose**

3. **Git**

### Deployment

1. **Clone the repository (After creation):**
    ```bash
    git clone [https://github.com/sam83045/ExamVault](https://github.com/sam83045/ExamVault)
    cd ExamVault
    ```

2. **Configuration: Create a `.env` file in the root directory to set environment variables.**

    ```bash
    # Example .env content
    # --- Database Configuration ---
    POSTGRES_USER=examuser
    POSTGRES_PASSWORD=securepassword
    POSTGRES_DB=exam_db

    # --- LLM Configuration (Change this based on your available VRAM) ---
    # Phi-3 Mini (3.8B) is recommended for 4GB VRAM.
    LLM_MODEL_NAME=phi3:3.8b-mini-instruct 
    ```

3. **Run Services: The `docker-compose.yml` launches all services, including pulling the specified Ollama model.**
    ```bash
    # This command builds and starts all services in detached mode
    docker compose up --build -d

    ```

**⚠️ RAM Constraint Management**
The `docker-compose.yml` is configured for Dynamic AI Stack Switching. To change your model due to a hardware upgrade or downgrade, simply edit the `LLM_MODEL_NAME` in your `.env` file and re-run the `docker compose up -d` command. The Ollama service will automatically pull the new model.