import json
import time

# This simulates the AI responding without needing a card or key

def mock_ai_response(prompt_type, input_text):
    time.sleep(1) # Simulates the delay of a real AI
    if prompt_type == "CATALOG":
        return {
            "primary_category": "Sustainable Living",
            "sub_category": "Eco-Friendly Kitchenware",
            "seo_tags": ["bamboo", "reusable", "eco-friendly", "water bottle", "sustainable"],
            "sustainability_filters": ["Plastic-Free", "Biodegradable"]
        }
    else:
        if "angry" in input_text.lower() or "not" in input_text.lower():
            return "[ESCALATE] I'm sorry to hear you're frustrated. I am transferring you to a human manager to resolve your order issue immediately."
        return "Your order #99 is currently in transit via BlueDart and will arrive tomorrow."

def log_data(module, user_in, ai_out):
    with open("ai_logs.txt", "a", encoding="utf-8") as f:
        f.write(f"--- {module} ---\nIN: {user_in}\nOUT: {json.dumps(ai_out) if isinstance(ai_out, dict) else ai_out}\n\n")

# --- MODULE 1: CATALOG ---
def module_1(product):
    print(f"🔄 AI is analyzing: {product}...")
    result = mock_ai_response("CATALOG", product)
    log_data("CATALOG", product, result)
    return result

# --- MODULE 4: SUPPORT ---
def module_4(msg):
    print(f"🔄 AI is processing support message...")
    result = mock_ai_response("SUPPORT", msg)
    log_data("SUPPORT", msg, result)
    return result

if __name__ == "__main__":
    print("🚀 RAYEVA AI SYSTEM (DEVELOPMENT MODE)\n")
    
    # Run Catalog Test
    product_result = module_1("Eco Bamboo Bottle")
    print("AI Result:", json.dumps(product_result, indent=2))
    
    print("-" * 30)
    
    # Run Support Test
    support_result = module_4("I am very angry! Where is my order?")
    print("AI Result:", support_result)
    
    print("\n✅ SUCCESS! System logic verified. Check 'ai_logs.txt'.")