# Quick Start Guide

Get up and running in 5 minutes!

## 1. Install Dependencies (2 minutes)

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Activate (Linux/Mac)
source venv/bin/activate

# Install packages
pip install -r requirements.txt
```

## 2. Configure API Key (1 minute)

Create `.env` file:

```bash
GROQ_API_KEY=your_key_here
```

Get free key at: https://console.groq.com

## 3. Run Application (30 seconds)

```bash
streamlit run app.py
```

Browser opens at `http://localhost:8501`

## 4. Use the Agent (2 minutes)

### Step 1: Upload Documents
- Go to "Knowledge Base" tab
- Upload files from `assets/support_docs/`
- Upload `assets/checkout.html`
- Click "Build Knowledge Base"

### Step 2: Generate Test Cases
- Go to "Test Cases" tab
- Select a prompt or write your own
- Click "Generate Test Cases"
- Review generated test cases

### Step 3: Generate Selenium Script
- Go to "Selenium Scripts" tab
- Select a test case
- Click "Generate Selenium Script"
- Download the script

## Done! 🎉

You now have:
- ✅ Documentation-grounded test cases
- ✅ Executable Selenium scripts
- ✅ No hallucinated features

## Next Steps

- Run the generated Selenium scripts
- Try different prompts for test case generation
- Add your own documentation
- Customize the agents in `agents/` folder

## Troubleshooting

**Issue:** ChromaDB error
```bash
pip install --upgrade chromadb
```

**Issue:** No Groq API key
- Use Ollama instead (select in UI)
- Install: https://ollama.ai
- Run: `ollama pull llama3.1`

**Issue:** Slow generation
- Groq is faster than Ollama
- Check internet connection
- Reduce document size

## Example Prompts

Try these in the Test Cases tab:

1. "Generate all positive and negative test cases for the discount code feature"
2. "Generate test cases for form validation"
3. "Generate test cases for cart functionality"
4. "Generate end-to-end test cases for complete checkout flow"
5. "Generate test cases for shipping method selection"

## Sample Output

See `examples/` folder for:
- `sample_test_cases.json` - Example generated test cases
- `sample_generated_test.py` - Example Selenium script

## Support

- Check `SETUP_GUIDE.md` for detailed instructions
- Check `DEMO_SCRIPT.md` for video demo guide
- Review code in `agents/` for customization
