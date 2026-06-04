from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY", "your-gsk-key-here"))

def generate_hypothesis(abstracts, disease):

    print(f"Generating hypothesis for: {disease}")

    

    prompt = f"""

    You are a drug discovery expert.

    Based on these research abstracts about {disease}:

    

    {abstracts[:3000]}

    

    Please identify:

    1. Top 3 drug targets

    2. Proposed mechanism of action

    3. Confidence score (1-10)

    

    Be concise and scientific.

    """

    

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[{"role": "user", "content": prompt}],

        max_tokens=500

    )

    

    return response.choices[0].message.content