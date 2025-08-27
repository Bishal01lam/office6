import os
import socket
import torch
import requests
import warnings

# ⚡ Use smaller model to speed up & reduce disk usage
MODEL_ID = "Qwen/Qwen1.5-0.5B-Chat"  # ~700MB instead of 3.7GB

# ✅ Use F: drive for model caching to avoid C: drive errors
os.environ["HF_HOME"] = r"F:\huggingface_cache"
os.environ["HF_HUB_CACHE"] = r"F:\huggingface_cache"
os.makedirs(os.environ["HF_HOME"], exist_ok=True)

# 🔕 Suppress unnecessary warnings
warnings.filterwarnings("ignore")

def check_dns():
    try:
        ip = socket.gethostbyname("huggingface.co")
        print(f"✅ huggingface.co resolved to {ip}")
        return True
    except Exception as e:
        print("❌ DNS resolution failed:", e)
        return False

def get_weather(lat, lon):
    try:
        r = requests.get(
            f"https://api.open-meteo.com/v1/forecast?latitude={lat}&longitude={lon}&current_weather=true",
            timeout=5  # ⏱️ Faster timeout
        )
        r.raise_for_status()
        data = r.json().get("current_weather", {})
        return (
            f"Kathmandu current temperature: {data.get('temperature')}°C, "
            f"windspeed: {data.get('windspeed')} km/h, "
            f"weather code: {data.get('weathercode')}"
        )
    except Exception as e:
        return f"❌ Failed to fetch weather: {e}"

def load_qwen_model(model_id):
    from transformers import AutoTokenizer, AutoModelForCausalLM
    print("⏳ Loading Qwen model (lightweight)...")
    tokenizer = AutoTokenizer.from_pretrained(model_id, trust_remote_code=True)
    model = AutoModelForCausalLM.from_pretrained(
        model_id,
        torch_dtype=torch.float32,
        device_map=None,
        trust_remote_code=True
    )
    return tokenizer, model

def main():
    if not check_dns():
        return

    print("⚙️ Running on:", "GPU" if torch.cuda.is_available() else "CPU")

    weather = get_weather(27.7172, 85.3240)
    print("🌤️", weather)

    tokenizer, model = load_qwen_model(MODEL_ID)

    prompt = f"Tell me about the weather in Kathmandu.\n\n{weather}"
    inputs = tokenizer(prompt, return_tensors="pt")
    output = model.generate(**inputs, max_new_tokens=50)  # ⏱️ Shorter output = faster
    answer = tokenizer.decode(output[0], skip_special_tokens=True)

    print("\n🤖 Qwen model response:\n", answer)

if __name__ == "__main__":
    main()
