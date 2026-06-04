from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY", "your-gsk-key-here"))

def simulate_admet(molecules, disease):

    print(f"Running ADMET simulation...")

    

    mol_list = "\n".join([

        f"- Formula: {m['formula']}, Weight: {m['weight']}"

        for m in molecules

    ])

    

    prompt = f"""

    You are a pharmaceutical expert.

    Analyze these drug candidate molecules for {disease}:

    

    {mol_list}

    

    For each molecule predict:

    1. Absorption (High/Medium/Low)

    2. Toxicity (Safe/Moderate/Toxic)

    3. Bioavailability score (1-10)

    4. Overall drug candidate score (1-10)

    

    Be concise and scientific.

    """

    

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[{"role": "user", "content": prompt}],

        max_tokens=500

    )

    

    return response.choices[0].message.content