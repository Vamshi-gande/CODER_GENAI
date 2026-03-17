import os
from dotenv import load_dotenv
import google.generativeai as genai

# Load environment variables
load_dotenv()

# Configure API key
api_key = os.getenv("GEMINI_API_KEY")
genai.configure(api_key=api_key)

# Use Gemini Flash model
model = genai.GenerativeModel("gemini-1.5-flash")

def refine_code(code_input):
    prompt = f"""
You are an expert software engineer.

Refine the following code:
- Improve readability
- Optimize performance
- Fix bugs if any
- Follow best practices

Return only the improved code.

Code:
{code_input}
"""

    response = model.generate_content(prompt)
    return response.text


if __name__ == "__main__":
    print("Paste your code (end with EOF / Ctrl+D):\n")
    
    user_code = ""
    try:
        while True:
            line = input()
            user_code += line + "\n"
    except EOFError:
        pass

    refined = refine_code(user_code)

    print("\n--- Refined Code ---\n")
    print(refined)