"""Test case generation agent using RAG + LLM."""
from typing import List, Dict, Optional
from agents.knowledge_base import KnowledgeBase
import os
import json


class TestCaseAgent:
    """Generates test cases based on documentation and user queries."""
    
    def __init__(self, knowledge_base: KnowledgeBase, llm_provider: str = "groq"):
        """Initialize test case agent."""
        self.kb = knowledge_base
        self.llm_provider = llm_provider
        self.groq_api_key = os.getenv("GROQ_API_KEY")
    
    def _call_groq(self, prompt: str) -> str:
        """Call Groq API."""
        try:
            from groq import Groq
            client = Groq(api_key=self.groq_api_key)
            
            response = client.chat.completions.create(
                model="llama-3.3-70b-versatile",  # Updated to current model
                messages=[{"role": "user", "content": prompt}],
                temperature=0.3,
                max_tokens=4000
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error calling Groq: {str(e)}"
    
    def _call_ollama(self, prompt: str) -> str:
        """Call Ollama local LLM."""
        try:
            import requests
            base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            model = os.getenv("OLLAMA_MODEL", "llama3.1")
            
            response = requests.post(
                f"{base_url}/api/generate",
                json={"model": model, "prompt": prompt, "stream": False}
            )
            return response.json()['response']
        except Exception as e:
            return f"Error calling Ollama: {str(e)}"
    
    def _call_llm(self, prompt: str) -> str:
        """Call configured LLM."""
        if self.llm_provider == "groq" and self.groq_api_key:
            return self._call_groq(prompt)
        else:
            return self._call_ollama(prompt)
    
    def generate_test_cases(self, user_query: str, n_context: int = 5) -> Dict:
        """Generate test cases based on user query and documentation."""
        # Retrieve relevant context
        context_docs = self.kb.query(user_query, n_results=n_context)
        
        # Build context string
        context_str = "\n\n".join([
            f"[Source: {doc['metadata']['source']}]\n{doc['content']}"
            for doc in context_docs
        ])
        
        # Build prompt
        prompt = f"""You are an expert QA engineer. Generate comprehensive test cases based STRICTLY on the provided documentation.

DOCUMENTATION CONTEXT:
{context_str}

USER REQUEST:
{user_query}

INSTRUCTIONS:
1. Generate test cases in JSON format
2. Include both positive and negative test scenarios
3. Each test case must reference the source document
4. Do NOT hallucinate features not mentioned in the documentation
5. Include Test_ID, Feature, Test_Scenario, Test_Steps, Expected_Result, and Grounded_In fields

OUTPUT FORMAT (JSON array):
[
  {{
    "Test_ID": "TC-001",
    "Feature": "Feature name",
    "Test_Scenario": "Description of test scenario",
    "Test_Steps": ["Step 1", "Step 2", "Step 3"],
    "Expected_Result": "Expected outcome",
    "Grounded_In": "source_document.md",
    "Test_Type": "Positive/Negative"
  }}
]

Generate the test cases now:"""
        
        # Call LLM
        response = self._call_llm(prompt)
        
        # Parse response
        try:
            # Extract JSON from response
            start_idx = response.find('[')
            end_idx = response.rfind(']') + 1
            if start_idx != -1 and end_idx > start_idx:
                json_str = response[start_idx:end_idx]
                test_cases = json.loads(json_str)
            else:
                test_cases = []
        except:
            test_cases = []
        
        return {
            "test_cases": test_cases,
            "context_used": context_docs,
            "raw_response": response
        }
    
    def format_test_cases_markdown(self, test_cases: List[Dict]) -> str:
        """Format test cases as markdown table."""
        if not test_cases:
            return "No test cases generated."
        
        md = "## Generated Test Cases\n\n"
        
        for tc in test_cases:
            md += f"### {tc.get('Test_ID', 'N/A')}: {tc.get('Feature', 'N/A')}\n\n"
            md += f"**Test Scenario:** {tc.get('Test_Scenario', 'N/A')}\n\n"
            md += f"**Test Type:** {tc.get('Test_Type', 'N/A')}\n\n"
            md += "**Test Steps:**\n"
            for i, step in enumerate(tc.get('Test_Steps', []), 1):
                md += f"{i}. {step}\n"
            md += f"\n**Expected Result:** {tc.get('Expected_Result', 'N/A')}\n\n"
            md += f"**Grounded In:** `{tc.get('Grounded_In', 'N/A')}`\n\n"
            md += "---\n\n"
        
        return md
