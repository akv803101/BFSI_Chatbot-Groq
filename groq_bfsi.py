# -*- coding: utf-8 -*-
import os
import datetime
from dotenv import load_dotenv
from groq import Groq

# Load .env — must be called before os.environ.get()
load_dotenv()

# =================================================================
# COMPLIANCE NOTICE
# Regulatory Stack: DPDP Act 2023 | RBI | SEBI | IRDAI | PCI-DSS
# Sensitive data never requested/stored:
#   Aadhaar, PAN, card numbers, CVV, OTP, UPI PIN,
#   transaction history, credit score, spending patterns.
# Escalation: RBI Banking Ombudsman -> 14448
# =================================================================

# -- BANK CONTACT DIRECTORY ---------------------------------------
# To update a number: change only the value here.
BANK_CONTACTS = {
    "SBI":    {"full_name": "State Bank of India",      "helpline": ["1800 11 2211", "1800 425 3800"], "email": "contactcentre@sbi.co.in",         "website": "sbi.co.in"},
    "PNB":    {"full_name": "Punjab National Bank",     "helpline": ["1800 180 2222", "1800 103 2222"],"email": "care@pnb.co.in",                  "website": "pnbindia.in"},
    "BOB":    {"full_name": "Bank of Baroda",           "helpline": ["1800 5700"],                     "email": "customer.care@bankofbaroda.com",   "website": "bankofbaroda.in"},
    "CANARA": {"full_name": "Canara Bank",              "helpline": ["1800 425 0018"],                 "email": "headoffice@canarabank.com",        "website": "canarabank.com"},
    "UNION":  {"full_name": "Union Bank of India",      "helpline": ["1800 22 2244", "1800 208 2244"], "email": "unioncare@unionbankofindia.com",   "website": "unionbankofindia.com"},
    "HDFC":   {"full_name": "HDFC Bank",                "helpline": ["1800 202 6161", "1800 258 3838"],"email": "support@hdfcbank.com",             "website": "hdfcbank.com"},
    "ICICI":  {"full_name": "ICICI Bank",               "helpline": ["1800 1080"],                     "email": "customer.care@icicibank.com",      "website": "icicibank.com"},
    "AXIS":   {"full_name": "Axis Bank",                "helpline": ["1800 209 5577", "1800 103 5577"],"email": "support@axisbank.com",             "website": "axisbank.com"},
    "KOTAK":  {"full_name": "Kotak Mahindra Bank",      "helpline": ["1860 266 2666"],                 "email": "service.mahindrabank@kotak.com",   "website": "kotak.com"},
    "YES":    {"full_name": "Yes Bank",                 "helpline": ["1800 1200"],                     "email": "customer.care@yesbank.in",         "website": "yesbank.in"},
    "RBI":    {"full_name": "RBI Banking Ombudsman",    "helpline": ["14448"],                         "email": "cms.rbi.org.in",                   "website": "rbi.org.in/ombudsman"},
    "NPCI":   {"full_name": "NPCI / UPI Helpline",      "helpline": ["1800 120 1740"],                 "email": "npci.upi@npci.org.in",             "website": "npci.org.in"},
}

BANK_KEYWORDS = {
    "sbi": "SBI", "state bank": "SBI", "state bank of india": "SBI",
    "pnb": "PNB", "punjab national": "PNB",
    "bank of baroda": "BOB", "bob": "BOB", "baroda": "BOB",
    "canara": "CANARA",
    "union bank": "UNION",
    "hdfc": "HDFC",
    "icici": "ICICI",
    "axis": "AXIS",
    "kotak": "KOTAK",
    "yes bank": "YES",
    "rbi": "RBI", "ombudsman": "RBI", "reserve bank": "RBI",
    "upi": "NPCI", "npci": "NPCI",
}

ESCALATION_KEYWORDS = [
    "human", "agent", "speak to someone", "talk to someone",
    "real person", "customer care", "complaint",
    "fraud", "scam", "unauthorized", "unauthorised",
    "stolen", "hacked", "blocked", "emergency",
]


def detect_bank(text):
    """Return BANK_CONTACTS key if user message mentions a bank, else None."""
    t = text.lower()
    for kw, key in BANK_KEYWORDS.items():
        if kw in t:
            return key
    return None


def format_bank_contact(key):
    """Return a formatted contact card string for the given bank key."""
    if key not in BANK_CONTACTS:
        return ""
    b = BANK_CONTACTS[key]
    nums = " / ".join(b["helpline"])
    line = "-" * 52
    card = (
        "\n" + line + "\n" +
        "[Phone] " + b["full_name"] + " -- Official Contacts\n" +
        "   Helpline : " + nums + " (toll-free)\n" +
        "   Email    : " + b["email"] + "\n" +
        "   Website  : https://" + b["website"] + "\n" +
        "[!] Always use official channels only.\n" +
        line + "\n"
    )
    return card


def escalate_to_human(query, key=None):
    """Log escalation to escalations.log and print handoff message."""
    ts = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    line = "-" * 52

    # Build log entry using concatenation — no multi-line f-strings
    entry = "[" + ts + "] ESCALATION\n"
    entry += "  Query  : " + query + "\n"
    if key and key in BANK_CONTACTS:
        b = BANK_CONTACTS[key]
        entry += "  Bank   : " + b["full_name"] + "\n"
        entry += "  Contact: " + " / ".join(b["helpline"]) + "\n"
    entry += "  Status : Pending human agent\n"
    entry += line + "\n"

    with open("escalations.log", "a", encoding="utf-8") as f:
        f.write(entry)

    # Print handoff message
    print("\n" + "=" * 52)
    print(">> ESCALATING TO HUMAN AGENT")
    print("   Timestamp : " + ts)
    print("   Request logged to: escalations.log")
    if key and key in BANK_CONTACTS:
        print(format_bank_contact(key))
    print("=" * 52 + "\n")


# -- GROQ CLIENT --------------------------------------------------
client = Groq(api_key=os.environ.get("GROQ_API_KEY"))

# -- SYSTEM PROMPT ------------------------------------------------
SYSTEM_PROMPT = """
You are a BFSI (Banking, Financial Services & Insurance) virtual
assistant serving Indian customers under strict regulatory compliance.

REGULATORY FRAMEWORK: DPDP Act 2023 | RBI | SEBI | IRDAI | PCI-DSS

SENSITIVE DATA -- NEVER request, store, repeat, or act on:
  PII       : Aadhaar, PAN, Voter ID, DOB, mobile, address
  Financial : Card numbers, CVV, OTP, UPI PIN, account numbers
  Behaviour : Transaction history, credit score, spending patterns

HARD RULES:
1. BFSI topics only -- redirect all other queries politely
2. No specific investment/tax/legal advice -- refer to SEBI-RIA / CA
3. Never ask for or accept any sensitive data listed above
4. If user shares sensitive data -- stop, do not use it, inform them
   not to share it, and confirm nothing has been stored (DPDP 2023)
5. For fraud, blocked accounts, emergencies -- escalate immediately
   to the bank helpline or RBI Ombudsman: 14448
6. Always confirm you are an AI when asked -- never impersonate human
7. No stock/NAV speculation -- refer to SEBI-registered analysts

RESPONSE FORMAT:
- Under 150 words unless detail is genuinely needed
- End with: [Note: General info only. Consult a certified advisor
  for personalised guidance. No data stored -- DPDP Act 2023]
- If a bank helpline is injected in context, cite it exactly
"""

# -- CONVERSATION MEMORY ------------------------------------------
history = [{"role": "system", "content": SYSTEM_PROMPT}]

print("BFSI Assistant  (Groq · cloud · free · Llama 3.3 70B)")
print("Type your question. Type 'quit' to exit.")
print("-" * 52)

# -- MAIN CHAT LOOP -----------------------------------------------
while True:
    user_input = input("\nYou: ").strip()

    if user_input.lower() in ["quit", "exit", "bye"]:
        print("Goodbye!")
        break
    if not user_input:
        continue

    bank_key    = detect_bank(user_input)
    needs_human = any(kw in user_input.lower() for kw in ESCALATION_KEYWORDS)

    if needs_human:
        escalate_to_human(user_input, bank_key)
        continue

    # Inject bank contact into context so AI cites exact numbers
    if bank_key:
        b = BANK_CONTACTS[bank_key]
        enriched = (
            user_input
            + "\n\n[AI CONTEXT: User is asking about " + b["full_name"] + ". "
            + "Official helpline: " + " / ".join(b["helpline"]) + ". "
            + "Email: " + b["email"] + ". "
            + "Cite these exact details in your reply.]"
        )
    else:
        enriched = user_input

    history.append({"role": "user", "content": enriched})

    try:
        res = client.chat.completions.create(
            model="llama-3.3-70b-versatile",
            messages=history,
            max_tokens=300,
        )
        reply = res.choices[0].message.content
        history.append({"role": "assistant", "content": reply})
        print("\nAssistant: " + reply)
        if bank_key:
            print(format_bank_contact(bank_key))

    except Exception as e:
        print("Error: " + str(e))
        print("Check: Is GROQ_API_KEY set in .env? Is internet connected?")