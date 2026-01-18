import os
from dotenv import load_dotenv

load_dotenv()

HF_API_TOKEN = os.getenv("HF_API_TOKEN")

# These models are proven to work with the free inference API
# Option 1: Use different models for variety
OPS_MODEL = "google/flan-t5-large"
FINANCE_MODEL = "google/flan-t5-large"
SALES_MODEL = "google/flan-t5-large"
HADES_MODEL = "google/flan-t5-large"

# Option 2: Or try GPT-2 (very reliable but older)
# OPS_MODEL = "openai-community/gpt2-large"
# FINANCE_MODEL = "openai-community/gpt2-large"
# SALES_MODEL = "openai-community/gpt2-large"
# HADES_MODEL = "openai-community/gpt2-large"

SUPERBASE_URL = os.getenv("SUPERBASE_URL")
SUPERBASE_KEY = os.getenv("SUPERBASE_KEY")
SUPERBASE_PUBLIC_KEY = os.getenv("SUPERBASE_PUBLIC_KEY")