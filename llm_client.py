import requests
import json

def query_llama(prompt, model="llama3.2"):
    
    #Send a prompt to Ollama and return the model's response.
    
    url = "http://localhost:11434/api/generate"
    data = {
        "model": model,
        "prompt": prompt
    }
    response = requests.post(url, json=data, stream=True)

    output = ""
    for line in response.iter_lines():
        if line:
            content = json.loads(line.decode("utf-8"))
            if "response" in content:
                output += content["response"]
    return output.strip()
