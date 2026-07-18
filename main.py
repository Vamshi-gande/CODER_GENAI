import os
import sys
from dotenv import load_dotenv
from google import genai

# Load environment variables
load_dotenv()

# Configure API key (The new SDK automatically looks for GEMINI_API_KEY in os.environ)
client = genai.Client()

def refine_code(code_input):
    prompt = f"""
You are an expert software engineer.

Refine the following code:
- Improve readability
- Optimize performance
- Fix bugs if any
- Follow best practices

Return only the improved code. Do not include markdown code block formatting.

Code:
{code_input}
"""

    # The new SDK uses client.models.generate_content
    response = client.models.generate_content(
        model="gemini-3.5-flash",
        contents=prompt,
    )
    
    # Strip any accidental markdown formatting the model might return
    cleaned_text = response.text.strip()
    if cleaned_text.startswith("```"):
        # Removes the opening ```python or ``` and the closing ```
        lines = cleaned_text.splitlines()
        if lines[0].startswith("```"):
            lines = lines[1:]
        if lines and lines[-1].startswith("```"):
            lines = lines[:-1]
        cleaned_text = "\n".join(lines)
        
    return cleaned_text


if __name__ == "__main__":
    # Check if OS is Windows or Unix to give proper user instructions
    eof_key = "Ctrl+Z then Enter" if sys.platform == "win32" else "Ctrl+D"
    print(f"Paste your code (end with {eof_key}):\n")
    
    user_code = ""
    try:
        while True:
            line = input()
            user_code += line + "\n"
    except EOFError:
        pass

    if not user_code.strip():
        print("No code provided. Exiting.")
        sys.exit()

    print("\nRefining your code with Gemini... Please wait...")
    refined = refine_code(user_code)

    print("\n--- Refined Code ---\n")
    print(refined)
