import google.generativeai as genai
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    print("❌ ERROR: GEMINI_API_KEY not found in .env file")
    exit(1)

# Configure Gemini
genai.configure(api_key=GEMINI_API_KEY)

# List all available models
print("=" * 60)
print("AVAILABLE GEMINI MODELS FOR YOUR API KEY")
print("=" * 60)

try:
    models = genai.list_models()
    
    print(f"\nTotal Models Available: {len(list(models))}\n")
    
    # List models again (since we consumed the iterator)
    models = genai.list_models()
    
    model_list = []
    for model in models:
        model_name = model.name
        display_name = model.display_name
        description = model.description
        
        # Extract just the model name (remove "models/" prefix)
        clean_name = model_name.replace("models/", "")
        
        model_list.append({
            'name': clean_name,
            'display_name': display_name,
            'description': description
        })
        
        print(f"Model Name: {clean_name}")
        print(f"Display Name: {display_name}")
        print(f"Description: {description}")
        print("-" * 60)
    
    # Show recommended models for content generation
    print("\n" + "=" * 60)
    print("RECOMMENDED MODELS FOR YOUR APP")
    print("=" * 60)
    
    recommended = [model for model in model_list if 'flash' in model['name'].lower() or 'pro' in model['name'].lower()]
    
    if recommended:
        for model in recommended:
            print(f"✓ {model['name']}")
    else:
        print("Top available models:")
        for i, model in enumerate(model_list[:5]):
            print(f"{i+1}. {model['name']}")
            
except Exception as e:
    print(f"❌ Error fetching models: {str(e)}")
    print("\nPossible issues:")
    print("1. Invalid API key in .env file")
    print("2. API key doesn't have proper permissions")
    print("3. Network connectivity issue")
