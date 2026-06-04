import requests

def get_molecules(disease):
    print(f"Searching molecules for: {disease}")
    
    url = "https://www.ebi.ac.uk/chembl/api/data/molecule"
    params = {
        "format": "json",
        "limit": 5,
        "molecule_type": "Small molecule"
    }
    
    response = requests.get(url, params=params)
    data = response.json()
    
    molecules = []
    for mol in data["molecules"]:
        molecules.append({
            "name": mol.get("pref_name", "Unknown"),
            "formula": mol.get("molecule_properties", {}).get("full_molformula", "N/A"),
            "weight": mol.get("molecule_properties", {}).get("full_mwt", "N/A")
        })
    
    return molecules