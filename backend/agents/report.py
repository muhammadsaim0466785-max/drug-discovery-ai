from groq import Groq
import os

client = Groq(api_key=os.environ.get("GROQ_API_KEY", "your-gsk-key-here"))

def generate_report(disease, hypothesis, molecules, simulation):

    print(f"Generating final report...")

    

    prompt = f"""

    You are a drug discovery report writer.

    Write a professional summary report for {disease} research:

    

    Hypothesis findings:

    {hypothesis}

    

    Molecules found:

    {molecules}

    

    ADMET Simulation:

    {simulation}

    

    Write a clear 3 paragraph report:

    1. Executive Summary

    2. Key Findings

    3. Recommendations

    """

    

    response = client.chat.completions.create(

        model="llama-3.3-70b-versatile",

        messages=[{"role": "user", "content": prompt}],

        max_tokens=600

    )

    

    return response.choices[0].message.content