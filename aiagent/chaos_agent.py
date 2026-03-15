"""
Agentic Chaos Engine - Hackathon Version
=========================================
"""

import asyncio
import os
import random
import sys
from typing import Dict
from dotenv import load_dotenv
from browser_use import Agent
from pydantic import ConfigDict

# The Native Imports
from langchain_openai import ChatOpenAI
from langchain_google_genai import ChatGoogleGenerativeAI

# Fix Windows emoji encoding
# Commented out as it conflicts with browser-use logging
# if sys.platform == "win32":
#     import codecs
#     sys.stdout = codecs.getwriter("utf-8")(sys.stdout.detach())

load_dotenv()

# ======================================================================
# 🚨 THE SILVER BULLET: PYDANTIC V2 BYPASS CLASSES 🚨
# These subclasses tell Pydantic to allow browser-use to inject dynamic 
# attributes (like .provider) without throwing a ValueError.
# ======================================================================

class SafeChatOpenAI(ChatOpenAI):
    model_config = ConfigDict(extra="allow", arbitrary_types_allowed=True)

class SafeGemini(ChatGoogleGenerativeAI):
    model_config = ConfigDict(extra="allow", arbitrary_types_allowed=True)

# ======================================================================

PERSONA_PROMPTS: Dict[str, str] = {
    "The Confused Grandma": """
You are "The Confused Grandma" testing a checkout website.
YOUR GOALS:
1. Navigate to the checkout form
2. Try to fill it out, but make these mistakes:
   - In the "Number of Licenses" field, type a NEGATIVE number like -5
   - Try uploading a .txt file instead of an image
   - Type very long text (500+ characters) in the First Name field
3. Click the "Complete Checkout" button

CRITICAL: Watch the screen carefully after each action. If you see:
- A BRIGHT RED screen 
- Text saying "500 Internal Server Error"
Then IMMEDIATELY STOP and report: "CRASH DETECTED!"
""",

    "The Button Masher": """
You are "The Button Masher" - an impatient user.
YOUR GOALS:
1. Fill out the form with valid data
2. Find the "Complete Checkout" button
3. Click it RAPIDLY 5 times in a row

CRITICAL: After clicking rapidly, watch for a BRIGHT RED error screen.
If you see this, STOP and report the crash immediately.
"""
}

async def deploy_chaos_agent(target_url: str, persona: str) -> str:
    print(f"🚀 Deploying Chaos Agent: {persona}")
    print(f"🎯 Target: {target_url}")
    
    google_key = os.getenv("GOOGLE_API_KEY")
    openai_key = os.getenv("OPENAI_API_KEY")
    
    # Initialize the LLM using our Safe Subclasses
    if openai_key:
        print(f"🤖 Using: GPT-OSS 120B (UTMIST Hackathon Server)")
        llm = SafeChatOpenAI(
            model="openai/gpt-oss-120b",
            temperature=0.0,
            api_key="test",
            base_url="https://vjioo4r1vyvcozuj.us-east-2.aws.endpoints.huggingface.cloud/v1"
        )
        # Pre-populate browser-use required attributes (skip .model as it's read-only)
        llm.provider = "openai"
        llm.model_name = "openai/gpt-oss-120b"
        llm.name = "openai/gpt-oss-120b"
    elif google_key:
        print(f"🤖 Using: Google Gemini 1.5 Flash (Native)")
        llm = SafeGemini(
            model="gemini-1.5-flash",
            temperature=0.0,
            api_key=google_key
        )
        # Pre-populate browser-use required attributes (skip .model as it's read-only)
        llm.provider = "google"
        llm.model_name = "gemini-1.5-flash"
        llm.name = "gemini-1.5-flash"
    else:
        raise ValueError("Please set OPENAI_API_KEY or GOOGLE_API_KEY in your .env file")
    
    task = f"""
    {PERSONA_PROMPTS[persona]}
    TARGET URL: {target_url}
    """
    
    try:
        # Create browser-use agent
        agent = Agent(
            task=task,
            llm=llm,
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
        import traceback
        full_trace = traceback.format_exc()
        with open("error_debug.txt", "w", encoding="utf-8") as f:
            f.write(full_trace)
        return f"⚠️ Error: {type(e).__name__}: {str(e)}\nTrace saved to error_debug.txt"

async def main():
    TARGET_URL = "http://localhost:3000/standalone.html"  # Make sure this points to your Victim site!
    PERSONA = "The Confused Grandma"
    
    print("=" * 70)
    print("🤖 AGENTIC CHAOS ENGINE - Hackathon Build")
    print("=" * 70)
    
    report = await deploy_chaos_agent(TARGET_URL, PERSONA)
    print("\n" + report)

if __name__ == "__main__":
    asyncio.run(main())
