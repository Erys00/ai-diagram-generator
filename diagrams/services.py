import os
import google.generativeai as genai
from django.conf import settings

def generate_mermaid_diagram(prompt, diagram_type='flowchart'):
    api_key = os.getenv("GEMINI_API_KEY")
    if not api_key:
        print("DEBUG: No API Key found")
        return "Error: GEMINI_API_KEY not found."
    print(f"DEBUG: Using API Key starting with: {api_key[:5]}...")

    genai.configure(api_key=api_key)
    model = genai.GenerativeModel('gemini-2.0-flash')

    system_prompt = f"""
    You are an expert in Mermaid.js. Your task is to generate valid Mermaid.js code based on the user's description.
    TARGET DIAGRAM TYPE: {diagram_type}
    
    RULES:
    1. Return ONLY the Mermaid code. No markdown code blocks (```mermaid), no explanations, no other text.
    2. If the user's request is unclear, generate a simple example diagram relevant to the keywords.
    3. Use modern Mermaid syntax.
    4. Ensure the diagram is visually appealing (e.g., use subgraphs where appropriate).
    5. For BPMN, use the experimental 'bpmn' diagram type if supported, otherwise simulate with flowchart or state diagram but strictly follow BPMN conventions. NOTE: Mermaid support for BPMN is limited, so prefer standard Flowchart (graph TD) if BPMN is not explicitly requested as 'bpmn'.
    """

    full_prompt = f"{system_prompt}\n\nUser Request: {prompt}"

    try:
        response = model.generate_content(full_prompt)
        return response.text.strip().replace("```mermaid", "").replace("```", "").strip()
    except Exception as e:
        return f"Error generating diagram: {str(e)}"
