"""Streamlit UI for Autonomous QA Agent."""
import streamlit as st
import os
from agents.knowledge_base import KnowledgeBase
from agents.test_case_agent import TestCaseAgent
from agents.script_agent import ScriptAgent
from dotenv import load_dotenv
import json

# Load environment variables
load_dotenv()

# Page config
st.set_page_config(
    page_title="Autonomous QA Agent",
    page_icon="🤖",
    layout="wide"
)

# Initialize session state
if 'kb' not in st.session_state:
    st.session_state.kb = KnowledgeBase()
if 'test_cases' not in st.session_state:
    st.session_state.test_cases = []
if 'kb_built' not in st.session_state:
    st.session_state.kb_built = False
if 'uploaded_docs' not in st.session_state:
    st.session_state.uploaded_docs = []

# Title
st.title("Autonomous QA Agent")
st.markdown("Generate test cases and Selenium scripts from documentation")

# Sidebar
with st.sidebar:
    st.markdown("### About")
    st.markdown("""
    This agent:
    1. Ingests documentation
    2. Generates test cases using RAG
    3. Creates Selenium scripts
    """)

# Main content tabs
tab1, tab2, tab3 = st.tabs(["Knowledge Base", "Test Cases", "Selenium Scripts"])

# Tab 1: Knowledge Base Ingestion
with tab1:
    st.header("Phase 1: Knowledge Base Ingestion")
    
    col1, col2 = st.columns(2)
    
    with col1:
        st.subheader("Upload Support Documents")
        uploaded_files = st.file_uploader(
            "Upload documentation (MD, TXT, JSON)",
            type=['md', 'txt', 'json'],
            accept_multiple_files=True,
            key="support_docs"
        )
        
        if uploaded_files:
            st.success(f"✅ {len(uploaded_files)} document(s) uploaded")
            for file in uploaded_files:
                st.text(f"📄 {file.name}")
    
    with col2:
        st.subheader("Upload HTML File")
        html_file = st.file_uploader(
            "Upload checkout.html",
            type=['html', 'htm'],
            key="html_file"
        )
        
        if html_file:
            st.success(f"✅ {html_file.name} uploaded")
        
        # Option to paste HTML
        with st.expander("Or paste HTML content"):
            html_content = st.text_area(
                "Paste HTML here",
                height=200,
                key="html_paste"
            )
    
    # Build Knowledge Base button
    st.markdown("---")
    if st.button("Build Knowledge Base", type="primary", use_container_width=True):
        if not uploaded_files and not html_file and not html_content:
            st.error("❌ Please upload documents and HTML first")
        else:
            with st.spinner("Building knowledge base..."):
                try:
                    # Prepare documents
                    docs = []
                    
                    # Add support documents
                    if uploaded_files:
                        for file in uploaded_files:
                            content = file.read().decode('utf-8')
                            docs.append({
                                'content': content,
                                'filename': file.name
                            })
                    
                    # Add HTML
                    if html_file:
                        html_text = html_file.read().decode('utf-8')
                        docs.append({
                            'content': html_text,
                            'filename': html_file.name
                        })
                    elif html_content:
                        docs.append({
                            'content': html_content,
                            'filename': 'checkout.html'
                        })
                    
                    # Ingest documents
                    st.session_state.kb.ingest_documents(docs)
                    st.session_state.kb_built = True
                    st.session_state.uploaded_docs = docs
                    
                    st.success("✅ Knowledge Base Built Successfully!")
                    
                    # Check if HTML was included
                    has_html = st.session_state.kb.get_html_content() is not None
                    
                    # Show summary
                    if has_html:
                        st.info(f"""
                        **Summary:**
                        - {len(docs)} documents ingested
                        - Vector database created
                        - ✅ HTML content included
                        - Ready for test case generation
                        - Ready for Selenium script generation
                        """)
                    else:
                        st.warning(f"""
                        **Summary:**
                        - {len(docs)} documents ingested
                        - Vector database created
                        - ⚠️ No HTML content uploaded
                        - Ready for test case generation
                        - ❌ Selenium script generation not available (HTML required)
                        """)
                    
                except Exception as e:
                    st.error(f"❌ Error building knowledge base: {str(e)}")
    
    # Show status
    if st.session_state.kb_built:
        st.success("✅ Knowledge Base is ready")
        with st.expander("View ingested documents"):
            for doc in st.session_state.uploaded_docs:
                st.markdown(f"**{doc['filename']}** ({len(doc['content'])} characters)")

# Tab 2: Test Case Generation
with tab2:
    st.header("Phase 2: Test Case Generation")
    
    if not st.session_state.kb_built:
        st.warning("⚠️ Please build the knowledge base first (Tab 1)")
    else:
        st.markdown("### Generate Test Cases")
        
        user_query = st.text_area(
            "Enter your test case generation prompt:",
            height=100,
            placeholder="Example: Generate all positive and negative test cases for the discount code feature"
        )
        
        if st.button("Generate Test Cases", type="primary"):
            if not user_query:
                st.error("❌ Please enter a prompt")
            else:
                with st.spinner("Generating test cases..."):
                    try:
                        # Initialize agent (always use groq)
                        agent = TestCaseAgent(st.session_state.kb, "groq")
                        
                        # Generate test cases
                        result = agent.generate_test_cases(user_query)
                        
                        st.session_state.test_cases = result['test_cases']
                        
                        if st.session_state.test_cases:
                            st.success(f"✅ Generated {len(st.session_state.test_cases)} test cases")
                            
                            # Display test cases
                            st.markdown("### Generated Test Cases")
                            
                            for i, tc in enumerate(st.session_state.test_cases):
                                with st.expander(f"**{tc.get('Test_ID', f'TC-{i+1}')}**: {tc.get('Feature', 'N/A')}", expanded=i==0):
                                    col1, col2 = st.columns([2, 1])
                                    
                                    with col1:
                                        st.markdown(f"**Scenario:** {tc.get('Test_Scenario', 'N/A')}")
                                        st.markdown(f"**Type:** {tc.get('Test_Type', 'N/A')}")
                                        
                                        st.markdown("**Steps:**")
                                        for j, step in enumerate(tc.get('Test_Steps', []), 1):
                                            st.markdown(f"{j}. {step}")
                                        
                                        st.markdown(f"**Expected Result:** {tc.get('Expected_Result', 'N/A')}")
                                    
                                    with col2:
                                        st.markdown(f"**Grounded In:**")
                                        st.code(tc.get('Grounded_In', 'N/A'))
                            
                            # Show context used
                            with st.expander("View Retrieved Context"):
                                for doc in result['context_used']:
                                    st.markdown(f"**Source:** {doc['metadata']['source']}")
                                    st.text(doc['content'][:300] + "...")
                                    st.markdown("---")
                        else:
                            st.warning("⚠️ No test cases generated. Try a different prompt.")
                            st.text("Raw response:")
                            st.code(result['raw_response'])
                        
                    except Exception as e:
                        st.error(f"❌ Error generating test cases: {str(e)}")
        
        # Display existing test cases
        if st.session_state.test_cases:
            st.markdown("---")
            st.markdown("### Current Test Cases")
            st.info(f"{len(st.session_state.test_cases)} test cases available")

# Tab 3: Selenium Script Generation
with tab3:
    st.header("Phase 3: Selenium Script Generation")
    
    if not st.session_state.test_cases:
        st.warning("⚠️ Please generate test cases first (Tab 2)")
    elif not st.session_state.kb.get_html_content():
        st.error("❌ Selenium Script Generation Not Available")
        st.warning("""
        **No HTML content found in the knowledge base.**
        
        Selenium scripts can only be generated when HTML content is provided.
        
        **To generate Selenium scripts:**
        1. Go to the "Knowledge Base" tab
        2. Upload an HTML file (e.g., checkout.html)
        3. Rebuild the knowledge base
        4. Return here to generate scripts
        
        **Note:** Test cases can be generated from any documentation (MD, TXT, JSON),
        but Selenium scripts specifically require HTML content to identify web elements.
        """)
    else:
        st.markdown("### Select Test Case")
        
        # Create selection dropdown
        test_case_options = [
            f"{tc.get('Test_ID', f'TC-{i+1}')}: {tc.get('Feature', 'N/A')} - {tc.get('Test_Scenario', 'N/A')}"
            for i, tc in enumerate(st.session_state.test_cases)
        ]
        
        selected_tc_idx = st.selectbox(
            "Choose a test case:",
            range(len(test_case_options)),
            format_func=lambda x: test_case_options[x]
        )
        
        selected_tc = st.session_state.test_cases[selected_tc_idx]
        
        # Display selected test case
        with st.expander("View Selected Test Case", expanded=True):
            st.json(selected_tc)
        
        # Generate script button
        if st.button("Generate Selenium Script", type="primary"):
            with st.spinner("Generating Selenium script..."):
                try:
                    # Initialize script agent (always use groq)
                    script_agent = ScriptAgent(st.session_state.kb, "groq")
                    
                    # Generate script
                    script = script_agent.generate_selenium_script(selected_tc)
                    
                    st.success("✅ Selenium script generated!")
                    
                    # Display script
                    st.markdown("### Generated Selenium Script")
                    st.code(script, language='python')
                    
                    # Download button
                    st.download_button(
                        label="Download Script",
                        data=script,
                        file_name=f"{selected_tc.get('Test_ID', 'test')}_selenium.py",
                        mime="text/plain"
                    )
                    
                    # Instructions
                    st.info("""
                    **To run this script:**
                    1. Install Selenium: `pip install selenium`
                    2. Download ChromeDriver
                    3. Save the script to a .py file
                    4. Run: `python script_name.py`
                    """)
                    
                except Exception as e:
                    st.error(f"❌ Error generating script: {str(e)}")

# Footer
st.markdown("---")
st.markdown("Avani Joshi 22BCE3102")
