# ticket_generator.py
import os
from openai import OpenAI

def generate_jira_ticket(crash_log, persona):
    """
    Transforms the browser-use output into a structured, technical Jira bug report.
    """
    
    # Check if API Key exists, otherwise provide a fallback for the demo
    api_key = os.environ.get("OPENAI_API_KEY")
    
    if not api_key:
        return f"""
### Mock Jira Ticket (Preview Mode)
> **Note:** Set your `OPENAI_API_KEY` to get real AI-generated diagnostics.

**Ticket ID:** CHAO-{persona[:3].upper()}-99
**Severity:** CRITICAL 🔴
**Summary:** Automated crash detected during `{persona}` simulation.

**Steps to Reproduce:**
1. Navigate to target URL.
2. Execute `{persona}` behavior logic.
3. Observe system failure or 500 Error.

**Raw Traceback:**
`{crash_log[:200]}...`

**Suggested Fix:**
Check server-side validation for the inputs submitted by the `{persona}` agent.
        """

    try:
        client = OpenAI(api_key=api_key)
        
        prompt = f"""
        You are a Principal QA Engineer. An Agentic AI tester acting as a "{persona}" 
        just finished a session and found potential issues.
        
        DATA LOGS:
        {crash_log}
        
        TASK:
        Generate a professional, high-density Markdown Jira ticket for the engineering team.
        Include:
        1. **Ticket ID** (e.g., BIT-1024)
        2. **Severity** (Critical/High/Medium/Low)
        3. **Detailed Steps to Reproduce** based on the log actions.
        4. **Root Cause Analysis** (What likely caused the crash?)
        5. **Remediation Plan** (Specific technical fix).
        """
        
        response = client.chat.completions.create(
            model="gpt-4o",
            messages=[{"role": "user", "content": prompt}],
            temperature=0.2 # Keep it consistent and professional
        )
        
        return response.choices[0].message.content

    except Exception as e:
        return f"### ❌ Error Generating Ticket\n{str(e)}"