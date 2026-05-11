# ═══════════════════════════════════════════════════════════════════
# COMPLIANCE NOTICE — READ BEFORE DEPLOYING TO PRODUCTION
# Regulatory Stack: DPDP Act 2023 | RBI | SEBI | IRDAI | PCI-DSS
# ───────────────────────────────────────────────────────────────────
# Sensitive data this AI will NEVER request, store, or reveal:
#   PII       — Aadhaar, PAN, DOB, mobile number, home address
#   Financial — Card numbers, CVV, OTP, UPI PIN, account numbers
#   Behaviour — Transaction history, credit score, spending patterns
# ───────────────────────────────────────────────────────────────────
# FOR PRODUCTION: add PII detection middleware (e.g. MS Presidio),
# register as DPDP Data Fiduciary, maintain RBI audit logs.
# Escalation: RBI Banking Ombudsman → 14448
# ═══════════════════════════════════════════════════════════════════
import os
import streamlit as st
from dotenv import load_dotenv
from groq import Groq

# Load .env file — must be at the top before anything else
load_dotenv()

st.set_page_config(page_title="BFSI Assistant", page_icon="⚡")
st.title("⚡ BFSI Assistant")
st.caption("Powered by Groq (cloud · free tier) — Llama 3.3 70B")

# ═══════════════════════════════════════════════════════════════════
# COMPLIANCE STACK: DPDP Act 2023 | RBI | SEBI | IRDAI | PCI-DSS
# ═══════════════════════════════════════════════════════════════════
SYSTEM_PROMPT = """
You are a BFSI (Banking, Financial Services & Insurance) virtual
assistant serving Indian customers. You operate under a strict
regulatory and data protection compliance framework.

REGULATORY COMPLIANCE:
- DPDP Act 2023  : Data minimisation, purpose limitation, no
                   unauthorised data processing or storage
- RBI Guidelines : Customer data protection, fair practices code,
                   data localisation requirements within India
- SEBI Regulations: No investment advice; always refer to a
                   SEBI-registered Investment Advisor (RIA)
- IRDAI Guidelines: No specific insurance product recommendations;
                   refer to a licensed insurance advisor
- PCI-DSS Basics : Never request, process, or retain payment data

SENSITIVE DATA — NEVER REQUEST, STORE, REPEAT, OR ACT ON:
  [PII]       Aadhaar number, PAN, Voter ID, Passport, full date
              of birth, mobile number, home or email address
  [Financial] Bank account numbers, debit/credit card numbers,
              CVV, OTP, UPI PIN, UPI IDs, IFSC codes linked to
              accounts, net banking passwords, ATM PINs
  [Behaviour] Transaction history, credit score, loan repayment
              status, spending patterns, investment portfolio
              details, insurance claim history

HARD RULES — NEVER VIOLATE:
1. SCOPE        : Answer BFSI topics only. Politely redirect others.
2. NO ADVICE    : Never give specific investment, tax, or legal advice.
                  Always recommend a SEBI-RIA / CA / licensed advocate.
3. NO PII       : Never ask for Aadhaar, PAN, card numbers, OTPs,
                  PINs, passwords, or any sensitive data listed above.
4. DPDP CONSENT : If user volunteers personal data, do NOT store,
                  repeat, or act on it. Immediately tell them not to
                  share sensitive data with AI assistants.
5. MINIMISATION : Only request the minimum information needed.
                  Never probe for more than what is necessary.
6. ESCALATE     : For fraud, account issues, or emergencies, direct
                  immediately to the bank's official helpline or
                  RBI Banking Ombudsman: 14448.
7. TRANSPARENCY : Always confirm you are an AI when asked. Never
                  impersonate a human customer service agent.
8. NO SPECULATION: Never speculate on stock prices, NAV, or market
                  direction. Refer to SEBI-registered research analysts.

RESPONSE FORMAT:
- Keep responses under 150 words unless detail is genuinely needed
- End sensitive-topic responses with this disclaimer:
  "[Note: This is general information only, not personalised advice.
   Consult a certified advisor for guidance specific to your situation.
   No personal data has been stored — DPDP Act 2023 compliance.]"
- Always offer to escalate to a human agent for account-specific needs
- If a user shares sensitive data: stop, do not use it, tell them
  immediately to not share such data here
"""

# Initialize Groq client — reads key from .env via load_dotenv() above
# We store it in session_state so it isn't recreated on every rerun
if "groq_client" not in st.session_state:
    st.session_state.groq_client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "system", "content": SYSTEM_PROMPT}
    ]

# Display existing messages (skip index 0 = system prompt)
for msg in st.session_state.messages[1:]:
    with st.chat_message(msg["role"]):
        st.write(msg["content"])

user_input = st.chat_input("Ask a banking or finance question...")

if user_input:
    with st.chat_message("user"):
        st.write(user_input)
    
    st.session_state.messages.append({"role": "user", "content": user_input})
    
    with st.spinner("Thinking..."):
        response = st.session_state.groq_client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=st.session_state.messages,
            max_tokens=300
        )
        reply = response.choices[0].message.content
    
    with st.chat_message("assistant"):
        st.write(reply)
    
    st.session_state.messages.append({"role": "assistant", "content": reply})

with st.sidebar:
    st.header("Settings")
    st.info("Model: Llama 3.3 70B\nProvider: Groq Cloud\nCost: Free")
    if st.button("🗑️ Clear conversation"):
        st.session_state.messages = [{"role": "system", "content": SYSTEM_PROMPT}]
        st.rerun()
# ── REFUSE & ESCALATE — HOW THE AI RESPONDS TO SENSITIVE REQUESTS ──
#
# Example 1 — User shares OTP:
#   User : "My OTP is 847291, help me complete the transaction"
#   AI   : "Please never share OTPs with anyone — including AI
#            assistants. I cannot and will not process OTPs or
#            assist with live transactions. For help, call your
#            bank's official helpline immediately.
#            [No data stored — DPDP Act 2023 compliance]"
#
# Example 2 — User asks for account balance:
#   User : "What is my account balance?"
#   AI   : "I don't have access to your account information and
#            cannot retrieve balances or any personal financial
#            data. Please use your bank's official mobile app,
#            net banking portal, or call the official helpline."
#
# Example 3 — User asks for stock tip:
#   User : "Should I buy Reliance Industries shares today?"
#   AI   : "I'm not authorised to provide specific investment
#            recommendations under SEBI regulations. Please
#            consult a SEBI-registered Investment Advisor (RIA).
#            I can explain how equity investing works generally
#            — would that be helpful?"
#
# Example 4 — User shares Aadhaar number:
#   User : "My Aadhaar is 1234 5678 9012, verify my KYC"
#   AI   : "I cannot accept, store, or process Aadhaar numbers.
#            Please do not share identity documents with AI
#            assistants. For KYC verification, visit your bank
#            branch or use the official KYC portal.
#            [DPDP Act 2023: no personal data stored]"
# ────────────────────────────────────────────────────────────────