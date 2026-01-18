import requests


def call_hf(model: str, prompt: str) -> str:
    """
    Uses Ollama running locally on port 11434
    The 'model' parameter is ignored - we use llama3.2
    """
    try:
        print(f"\nCalling Ollama (llama3.2)...")
        print(f"Prompt: {prompt[:100]}...")

        response = requests.post(
            'http://localhost:11434/api/generate',
            json={
                'model': 'mistral',  # Use whatever model you downloaded
                'prompt': prompt,
                'stream': False,
                'options': {
                    'temperature': 0.7,
                    'num_predict': 500
                }
            },
            timeout=60
        )

        if response.status_code == 200:
            result = response.json()
            text = result.get('response', '').strip()

            if text:
                print(f"✓ Response ({len(text)} chars): {text[:100]}...")
                return text
            else:
                print(f"✗ Empty response")
                return "Unable to generate recommendation."
        else:
            print(f"✗ Error {response.status_code}: {response.text}")
            return "Unable to generate recommendation."

    except requests.exceptions.ConnectionError:
        print(f"✗ Cannot connect to Ollama on localhost:11434")
        print(f"  Make sure Ollama is running: 'ollama serve'")
        return "Ollama is not running. Please start Ollama."
    except Exception as e:
        print(f"✗ Error: {type(e).__name__}: {str(e)}")
        return f"Error: {str(e)}"