from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from agents.literature import search_pubmed
from agents.hypothesis import generate_hypothesis
from agents.molecular import get_molecules
from agents.simulation import simulate_admet
from agents.report import generate_report

app = FastAPI(title="Drug Discovery API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"]
)

class Query(BaseModel):
    disease: str

@app.get("/")
def root():
    return {"status": "Drug Discovery API is running!"}

@app.post("/api/run")
def run_pipeline(query: Query):
    # Step 1 - Literature Agent
    print("Step 1: Searching PubMed...")
    abstracts = search_pubmed(query.disease)
    
    # Step 2 - Hypothesis Agent
    print("Step 2: Generating hypothesis...")
    hypothesis = generate_hypothesis(abstracts, query.disease)
    
    # Step 3 - Molecular Agent
    print("Step 3: Getting molecules...")
    molecules = get_molecules(query.disease)
    
    # Step 4 - Simulation Agent
    print("Step 4: Running ADMET simulation...")
    simulation = simulate_admet(molecules, query.disease)
    
    # Step 5 - Report Agent
    print("Step 5: Generating final report...")
    report = generate_report(query.disease, hypothesis, molecules, simulation)
    
    return {
        "status": "done",
        "disease": query.disease,
        "abstracts": abstracts[:500],
        "hypothesis": hypothesis,
        "molecules": molecules,
        "simulation": simulation,
        "report": report
    }