"""
Agentic Chaos Engine - Hackathon Version
=========================================
Supports OpenAI (recommended) or Google Gemini (experimental)
"""

import asyncio
import os
import random
import sys
from typing import Dict
from dotenv import load_dotenv
from browser_use import Agent
from langchain_openai import ChatOpenAI

# Fix Windows emoji encoding
if sys.platform == "win32":
    import codecs
    sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

# Load environment variables
load_dotenv()

# Persona Prompts - Testing Strategies
PERSONA_PROMPTS: Dict[str, str] = {
    "The Confused Grandma": """
You are "The Confused Grandma" testing a checkout website. You don't understand computers well.
YOUR GOALS:
1. Navigate to the checkout form
2. Try to fill it out, but make these mistakes:
   - In the "Number of Licenses" field, type a NEGATIVE number like -5 or -10
   - Try uploading a .txt file instead of an image for the logo
   - Type very long text (500+ characters) in the First Name field
3. Click the "Complete Checkout" button

CRITICAL: Watch the screen carefully after each action. If you see:
- A BRIGHT RED screen 
- Text saying "500 Internal Server Error"
- Text saying "FATAL ERROR" or "UNHANDLED EXCEPTION"
Then IMMEDIATELY STOP and report: "CRASH DETECTED!"
""",

    "The Button Masher": """
You are "The Button Masher" - an impatient user who clicks buttons multiple times.
YOUR GOALS:
1. Navigate to the checkout form
2. Fill out the form with ANY valid data
3. Find the "Complete Checkout" button
4. Click it RAPIDLY 5-7 times in a row as fast as possible

CRITICAL: After clicking rapidly, watch for a BRIGHT RED error screen.
If you see this, STOP and report the crash immediately.
""",

    "The Malicious Actor": """
You are "The Malicious Actor" testing a website for security vulnerabilities.
YOUR GOALS:
1. Navigate to the checkout form
2. Try to inject SQL or XSS payloads into the fields:
   - Enter `<script>alert(1)</script>` in text fields
   - Enter `' OR 1=1 --` in text fields
3. Click the "Complete Checkout" button

CRITICAL: Watch the screen carefully after each action. If you see:
- A BRIGHT RED screen 
- Text saying "500 Internal Server Error"
- Text saying "FATAL ERROR" or "UNHANDLED EXCEPTION"
- Database error messages
Then IMMEDIATELY STOP and report: "CRASH DETECTED!"
""",

    "The Form Spammer": """
You are "The Form Spammer" testing how a website handles extremely large inputs.
YOUR GOALS:
1. Navigate to the checkout form
2. Fill out the form, but make these mistakes:
   - Type very long text (500+ characters) in every text field you can find. Just paste the same long string repeatedly.
3. Click the "Complete Checkout" button

CRITICAL: Watch the screen carefully after each action. If you see:
- A BRIGHT RED screen 
- Text saying "500 Internal Server Error"
- Text saying "FATAL ERROR" or "UNHANDLED EXCEPTION"
Then IMMEDIATELY STOP and report: "CRASH DETECTED!"
"""
}

async def deploy_chaos_agent(target_url: str, persona: str) -> str:
    """Deploy the Chaos Agent to test the target website"""
    
    if persona not in PERSONA_PROMPTS:
        available = ", ".join(PERSONA_PROMPTS.keys())
        raise ValueError(f"Invalid persona. Available: {available}")
    
    print(f"🚀 Deploying Chaos Agent: {persona}")
    print(f"🎯 Target: {target_url}")
    
    # Check for API keys
    google_key = os.getenv("GOOGLE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    if not google_key and not openai_key:
        print("\n⚠️  NO API KEY FOUND!")
        print("\nOption 1 - OpenAI (Most Compatible with browser-use):")
        print("  1. Get key from: https://platform.openai.com/api-keys")
        print("  2. Set: $env:OPENAI_API_KEY='sk-xxxx'")
        print("\nOption 2 - Google Gemini (FREE but experimental):")
        print("  1. Get key from: https://aistudio.google.com/app/apikey")
        print("  2. Set: $env:GOOGLE_API_KEY='AIza...'")
        raise ValueError("API key required")
    
    # Try OpenAI first (best browser-use compatibility)
    if openai_key:
        print(f"🤖 Using: OpenAI GPT-4o-mini")
        llm = ChatOpenAI(
            model="gpt-4o-mini",
            temperature=0.0,
            api_key=openai_key
        )
    # Fall back to Gemini through OpenAI-compatible endpoint
    else:
        print(f"🤖 Using: Google Gemini via OpenAI compatibility layer")
        print("⚠️  Note: This may have compatibility issues")
        llm = ChatOpenAI(
            base_url="https://generativelanguage.googleapis.com/v1beta/openai/",
            api_key=google_key,
            model="gemini-1.5-flash",
            temperature=0.0
        )
    
    task = f"""
    {PERSONA_PROMPTS[persona]}
    TARGET URL: {target_url}
    """
    
    try:
        # Create browser-use agent
        agent = Agent(
            task=task,
            llm=llm,
            use_vision=True,  # Gemini has native Vision - let it see the crashes!
        )
        
        # Run the agent
        result = await agent.run()
        
        ticket_id = f"CHAO-{random.randint(100, 999)}"
        
        report = f"""
# 🔥 Chaos Engine - Test Report
**Ticket ID:** `{ticket_id}`  
**Target:** `{target_url}`  
**Persona:** `{persona}`  

## 📋 Agent Report
{str(result)}
"""
        return report
        
    except Exception as e:
        # Capture full traceback
        import traceback
        full_trace = traceback.format_exc()
        
        with open("error_debug.txt", "w", encoding="utf-8") as f:
            f.write("FULL ERROR TRACEBACK\n")
            f.write("="*80 + "\n")
            f.write(full_trace)
            f.write("\n" + "="*80 + "\n")
            f.write(f"\nError type: {type(e).__name__}\n")
            f.write(f"Error message: {str(e)}\n")
        
        print(f"\n🔴 ERROR DETAILS SAVED TO error_debug.txt")
        print(f"Error: {type(e).__name__}: {str(e)}")
        
        return f"⚠️ Error Report\nError: {type(e).__name__}: {str(e)}\nFull trace saved to error_debug.txt"

def run_chaos_agent(url: str, persona: str) -> str:
    """Synchronous wrapper for deploy_chaos_agent used by Streamlit."""
    return asyncio.run(deploy_chaos_agent(url, persona))

async def main():
    TARGET_URL = "http://localhost:3000/standalone.html"  # Fixed path to victim site
    PERSONA = "The Confused Grandma"
    
    print("=" * 70)
    print("🤖 AGENTIC CHAOS ENGINE - Hackathon Build")
    print("=" * 70)
    
    report = await deploy_chaos_agent(TARGET_URL, PERSONA)
    print("\n" + report)

if __name__ == "__main__":
    asyncio.run(main())