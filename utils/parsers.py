"""Document parsing utilities for various file formats."""
import json
from pathlib import Path
from typing import Dict, List


def parse_markdown(content: str, filename: str) -> Dict:
    """Parse markdown content."""
    return {
        "content": content,
        "source": filename,
        "type": "markdown"
    }


def parse_text(content: str, filename: str) -> Dict:
    """Parse plain text content."""
    return {
        "content": content,
        "source": filename,
        "type": "text"
    }


def parse_json(content: str, filename: str) -> Dict:
    """Parse JSON content."""
    try:
        data = json.loads(content)
        # Convert JSON to readable text
        formatted = json.dumps(data, indent=2)
        return {
            "content": formatted,
            "source": filename,
            "type": "json",
            "data": data
        }
    except json.JSONDecodeError:
        return {
            "content": content,
            "source": filename,
            "type": "json",
            "error": "Invalid JSON"
        }


def parse_html(content: str, filename: str) -> Dict:
    """Parse HTML content."""
    return {
        "content": content,
        "source": filename,
        "type": "html"
    }


def parse_document(content: str, filename: str) -> Dict:
    """Parse document based on file extension."""
    ext = Path(filename).suffix.lower()
    
    parsers = {
        '.md': parse_markdown,
        '.txt': parse_text,
        '.json': parse_json,
        '.html': parse_html,
        '.htm': parse_html,
    }
    
    parser = parsers.get(ext, parse_text)
    return parser(content, filename)


def chunk_text(text: str, chunk_size: int = 1000, overlap: int = 200) -> List[str]:
    """Split text into overlapping chunks."""
    chunks = []
    start = 0
    text_len = len(text)
    
    while start < text_len:
        end = start + chunk_size
        chunk = text[start:end]
        
        # Try to break at sentence boundary
        if end < text_len:
            last_period = chunk.rfind('.')
            last_newline = chunk.rfind('\n')
            break_point = max(last_period, last_newline)
            
            if break_point > chunk_size // 2:
                chunk = chunk[:break_point + 1]
                end = start + break_point + 1
        
        chunks.append(chunk.strip())
        start = end - overlap
    
    return [c for c in chunks if c]
