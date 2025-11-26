# Autonomous QA Agent for Test Case and Script Generation

An intelligent QA agent that generates test cases and Selenium scripts from project documentation using RAG (Retrieval Augmented Generation).

## Requirements

- Python 3.9 or higher
- Groq API key (free at https://console.groq.com)

## Setup Instructions

### 1. Install Dependencies

```bash
# Create virtual environment
python -m venv venv

# Activate virtual environment
# Windows:
venv\Scripts\activate
# Linux/Mac:
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

### 2. Configure API Key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

Get your free API key from: https://console.groq.com

## How to Run

### Option 1: Streamlit Only (Recommended)

```bash
streamlit run app.py
```

The application will open in your browser at `http://localhost:8501`

### Option 2: FastAPI Backend + Streamlit

**Terminal 1 - Start Backend:**
```bash
python backend.py
```
Backend runs at `http://localhost:8000`

**Terminal 2 - Start Frontend:**
```bash
streamlit run app.py
```

## How to Use the System

### Step 1: Build Knowledge Base
1. Go to the **"Knowledge Base"** tab
2. Upload support documents (MD, TXT, JSON files)
3. Upload HTML file (required for Selenium script generation)
4. Click **"Build Knowledge Base"**
5. Wait for confirmation message

### Step 2: Generate Test Cases
1. Go to the **"Test Cases"** tab
2. Select a prompt or write your own
3. Click **"Generate Test Cases"**
4. Review the generated test cases
5. Each test case includes:
   - Test ID and feature name
   - Test scenario description
   - Step-by-step test steps
   - Expected results
   - Source document reference (grounded in documentation)

### Step 3: Generate Selenium Scripts
1. Go to the **"Selenium Scripts"** tab
2. Select a test case from the dropdown
3. Click **"Generate Selenium Script"**
4. Review the generated Python script
5. Click **"Download Script"** to save it
6. Run the script: `python script_name.py`

**Note:** Selenium script generation requires HTML content. If you only uploaded documentation files (MD, TXT, JSON), you can generate test cases but not Selenium scripts.

## Support Documents Included

This project includes sample assets for an e-commerce checkout page:

### 1. checkout.html
A single-page checkout application with:
- Product listing (Laptop, Wireless Mouse, USB-C Cable)
- Shopping cart with quantity management
- Discount code input (SAVE15, SAVE10)
- Customer details form (Name, Email, Address)
- Form validation with error messages
- Shipping method selection (Standard, Express)
- Payment method selection (Credit Card, PayPal)
- Payment confirmation

### 2. product_specs.md
Product specifications including:
- Discount code rules (SAVE15 = 15% off, SAVE10 = 10% off)
- Shipping options and costs
- Product details and pricing
- Cart functionality rules
- Payment methods

### 3. ui_ux_guide.txt
UI/UX guidelines including:
- Form validation rules
- Error message formats
- Button styling specifications
- Success message requirements
- Layout guidelines

### 4. api_endpoints.json
API specifications including:
- Endpoint definitions
- Request/response formats
- Validation rules
- Error codes

### 5. test_strategy.md
Testing approach including:
- Test priorities
- Test types (functional, negative, UI)
- Test coverage requirements
- Automation strategy

### 6. user_flows.md
User journey documentation including:
- Successful purchase flows
- Failed purchase scenarios
- Edge cases
- Common user errors

## Project Structure

```
qa-agent/
├── app.py                    # Streamlit UI
├── backend.py                # FastAPI backend (optional)
├── agents/                   # Core agent logic
│   ├── knowledge_base.py     # Document ingestion & vector DB
│   ├── test_case_agent.py    # Test case generation
│   └── script_agent.py       # Selenium script generation
├── utils/                    # Utility modules
│   ├── parsers.py            # Document parsers
│   └── embeddings.py         # Embedding generation
├── assets/                   # Sample files
│   ├── checkout.html
│   └── support_docs/
├── examples/                 # Sample outputs
│   ├── sample_test_cases.json
│   └── sample_generated_test.py
├── requirements.txt          # Python dependencies
└── .env                      # API key configuration
```

## Technology Stack

- **Frontend**: Streamlit
- **Backend**: FastAPI (optional)
- **Vector Database**: ChromaDB
- **Embeddings**: sentence-transformers
- **LLM**: Groq API (llama-3.3-70b-versatile)
- **Test Automation**: Selenium WebDriver

## Key Features

- ✅ Multi-format document ingestion (MD, TXT, JSON, HTML)
- ✅ RAG-based test case generation (no hallucinations)
- ✅ Selenium script generation with accurate selectors
- ✅ Document grounding verification
- ✅ Intuitive web interface
- ✅ Downloadable test scripts

## License

MIT License - See LICENSE file for details
