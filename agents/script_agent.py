"""Selenium script generation agent."""
from typing import Dict, Optional
from agents.knowledge_base import KnowledgeBase
import os
import re


class ScriptAgent:
    """Generates Selenium test scripts from test cases."""
    
    def __init__(self, knowledge_base: KnowledgeBase, llm_provider: str = "groq"):
        """Initialize script agent."""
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
                temperature=0.2,
                max_tokens=3000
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
    
    def generate_selenium_script(self, test_case: Dict) -> str:
        """Generate Selenium Python script for a test case."""
        # Get HTML content
        html_content = self.kb.get_html_content()
        if not html_content:
            return "Error: No HTML content available. Please upload checkout.html first."
        
        # Retrieve relevant documentation
        query = f"{test_case.get('Feature', '')} {test_case.get('Test_Scenario', '')}"
        context_docs = self.kb.query(query, n_results=3)
        
        context_str = "\n\n".join([
            f"[Source: {doc['metadata']['source']}]\n{doc['content']}"
            for doc in context_docs
        ])
        
        # Build prompt
        prompt = f"""You are an expert Selenium test automation engineer. Generate a complete, runnable Python Selenium script for the following test case.

TEST CASE:
Test ID: {test_case.get('Test_ID', 'N/A')}
Feature: {test_case.get('Feature', 'N/A')}
Scenario: {test_case.get('Test_Scenario', 'N/A')}
Steps: {', '.join(test_case.get('Test_Steps', []))}
Expected Result: {test_case.get('Expected_Result', 'N/A')}

RELEVANT DOCUMENTATION:
{context_str}

HTML STRUCTURE (excerpt):
{html_content[:2000]}...

REQUIREMENTS:
1. Use Python with Selenium WebDriver
2. Use Chrome WebDriver
3. Use appropriate selectors (ID, name, CSS, XPath) based on the actual HTML
4. Include proper waits and error handling
5. Add assertions to verify expected results
6. Include comments explaining each step
7. Make the script fully executable
8. Use unittest or pytest framework
9. Handle both positive and negative scenarios appropriately

Generate ONLY the Python code, no explanations:"""
        
        # Call LLM
        response = self._call_llm(prompt)
        
        # Extract Python code from response
        code = self._extract_code(response)
        
        return code
    
    def _extract_code(self, response: str) -> str:
        """Extract Python code from LLM response."""
        # Try to find code blocks
        code_pattern = r'```python\n(.*?)\n```'
        matches = re.findall(code_pattern, response, re.DOTALL)
        
        if matches:
            return matches[0]
        
        # Try without language specifier
        code_pattern = r'```\n(.*?)\n```'
        matches = re.findall(code_pattern, response, re.DOTALL)
        
        if matches:
            return matches[0]
        
        # Return as-is if no code blocks found
        return response.strip()
