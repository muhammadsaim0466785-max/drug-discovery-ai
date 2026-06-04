import requests

def search_pubmed(disease, max_results=5):
    print(f"Searching PubMed for: {disease}")
    
    # Step 1 - Search for IDs
    search_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/esearch.fcgi"
    params = {
        "db": "pubmed",
        "term": disease,
        "retmax": max_results,
        "retmode": "json"
    }
    response = requests.get(search_url, params=params)
    ids = response.json()["esearchresult"]["idlist"]
    print(f"Found {len(ids)} papers")
    
    # Step 2 - Fetch abstracts
    fetch_url = "https://eutils.ncbi.nlm.nih.gov/entrez/eutils/efetch.fcgi"
    fetch_params = {
        "db": "pubmed",
        "id": ",".join(ids),
        "retmode": "text",
        "rettype": "abstract"
    }
    abstracts = requests.get(fetch_url, params=fetch_params).text
    return abstracts