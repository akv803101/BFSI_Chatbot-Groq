<div align="center">

# ⚡ BFSI Chatbot — Powered by Groq

**An AI-powered Banking, Financial Services & Insurance assistant for Indian customers,  
built on Groq's ultra-fast inference with Llama 3.3 70B.**

[![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?style=for-the-badge&logo=python&logoColor=white)](https://python.org)
[![Groq](https://img.shields.io/badge/Groq-Cloud%20Free-F55036?style=for-the-badge&logoColor=white)](https://groq.com)
[![Streamlit](https://img.shields.io/badge/Streamlit-Web%20UI-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)](https://streamlit.io)
[![DPDP Compliant](https://img.shields.io/badge/DPDP%20Act%202023-Compliant-2ECC71?style=for-the-badge)](https://digitalindia.gov.in)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow?style=for-the-badge)](LICENSE)

[Features](#-features) · [Quick Start](#-quick-start) · [Architecture](#-architecture) · [Compliance](#-regulatory-compliance) · [Banks](#-bank-contact-directory)

</div>

---

## Overview

BFSI Chatbot is a regulatory-compliant virtual assistant designed for Indian banking and finance customers. It answers questions on banking products, loans, insurance, investments, and UPI — while strictly refusing to handle any sensitive personal or financial data.

| Interface | File | Description |
|-----------|------|-------------|
| Terminal CLI | `groq_bfsi.py` | Interactive chat loop with bank detection & escalation |
| Web UI | `groq_app.py` | Streamlit interface with full conversation history |
| Multi-provider | `config.py` | Switch LLM backend in a single line |
| API test | `test_groq.py` | Verify your Groq key works before running |

---

## Features

- **Ultra-fast inference** via Groq Cloud free tier — Llama 3.3 70B at sub-second latency
- **Bank detection** — identifies which bank a user is asking about and injects official contact details into the AI context automatically
- **Human escalation** — detects fraud/emergency keywords, logs events to `escalations.log`, and surfaces the correct helpline
- **12-bank contact directory** — SBI, HDFC, ICICI, Axis, Kotak, PNB, Canara, Union, Yes Bank, RBI Ombudsman, and NPCI/UPI
- **Multi-provider switching** — Groq Cloud, Ollama (local), or Claude Sonnet 4, swapped via a single config change
- **Full compliance baked in** — DPDP Act 2023, RBI, SEBI, IRDAI, and PCI-DSS rules enforced at the system-prompt level
- **Conversation memory** — multi-turn history maintained in-session for coherent dialogue

---

## Architecture

```mermaid
flowchart TD
    User([👤 User]) -->|Message| Router{{"🔀 Input Router"}}

    Router -->|"Escalation keyword detected\nfraud · blocked · hacked · stolen"| Escalate["🚨 Escalation Handler\n─────────────────\nLogs to escalations.log\nShows official helpline"]
    Router -->|"Bank name detected\n(SBI / HDFC / ICICI …)"| BankDB[("🏦 Bank Contact\nDirectory\n─────────────\n12 institutions")]
    Router -->|"General BFSI query"| Context["📋 Context Builder"]

    BankDB -->|"Inject official\nhelpline + email"| Context
    Context -->|"Enriched message"| History["💬 Conversation\nHistory Buffer"]

    History --> LLM{{"🤖 LLM Provider\nconfig.py"}}

    LLM -->|LLM_PROVIDER = groq| Groq["⚡ Groq Cloud\nLlama 3.3 70B\nFree tier"]
    LLM -->|LLM_PROVIDER = ollama| Ollama["🦙 Ollama\nLlama 3.2 3B\nRuns locally"]
    LLM -->|LLM_PROVIDER = claude| Claude["🔮 Anthropic\nClaude Sonnet 4\nAPI key required"]

    Groq --> Reply["✅ Compliant Reply\n+ Bank Contact Card"]
    Ollama --> Reply
    Claude --> Reply

    Escalate --> HumanAgent["👨‍💼 Human Agent\n+ Official Bank Helpline"]

    Reply --> User
    HumanAgent --> User

    style User fill:#4A90D9,color:#fff,stroke:#2c6fad
    style Router fill:#555,color:#fff,stroke:#333
    style Groq fill:#F55036,color:#fff,stroke:#c73a20
    style Ollama fill:#4CAF50,color:#fff,stroke:#388E3C
    style Claude fill:#7B68EE,color:#fff,stroke:#5a4fcf
    style BankDB fill:#FF8C00,color:#fff,stroke:#cc7000
    style Escalate fill:#DC143C,color:#fff,stroke:#a00e2b
    style HumanAgent fill:#20B2AA,color:#fff,stroke:#178a83
    style History fill:#6c757d,color:#fff,stroke:#495057
    style LLM fill:#333,color:#fff,stroke:#111
```

---

## Regulatory Compliance

Indian financial regulations are a first-class requirement — not an afterthought.

```
╔══════════════════════════════════════════════════════════════════╗
║                  REGULATORY COMPLIANCE STACK                     ║
╠══════════════════╦═══════════════════════════════════════════════╣
║  DPDP Act 2023   ║  Data minimisation · Purpose limitation       ║
║  RBI Guidelines  ║  Fair practices code · Data localisation      ║
║  SEBI            ║  No investment advice · Refer to RIA          ║
║  IRDAI           ║  No specific product recommendations          ║
║  PCI-DSS         ║  Never request or process payment card data   ║
╠══════════════════╩═══════════════════════════════════════════════╣
║  DATA THIS AI WILL NEVER TOUCH                                   ║
║  PII       : Aadhaar · PAN · Voter ID · DOB · Mobile number     ║
║  Financial : Card numbers · CVV · OTP · UPI PIN · Account no.   ║
║  Behaviour : Credit score · Transaction history · Portfolios    ║
╠══════════════════════════════════════════════════════════════════╣
║  ESCALATION → RBI Banking Ombudsman : 14448                     ║
╚══════════════════════════════════════════════════════════════════╝
```

---

## Quick Start

### Prerequisites

- Python 3.9 or later
- A free [Groq API key](https://console.groq.com)

### 1 · Clone & install

```bash
git clone https://github.com/akv803101/BFSI_Chatbot-Groq.git
cd BFSI_Chatbot-Groq
pip install groq python-dotenv streamlit
```

### 2 · Set your API key

Create a `.env` file in the project root:

```
GROQ_API_KEY=your_groq_api_key_here
```

### 3 · Verify the connection

```bash
python test_groq.py
```

You should see a one-sentence explanation of KYC printed to the terminal. If that works, you're ready.

### 4 · Choose your interface

**Terminal CLI**
```bash
python groq_bfsi.py
```

**Web UI (Streamlit)**
```bash
streamlit run groq_app.py
```

---

## Provider Switching

Open `config.py` and change **one line** to swap the LLM backend:

```python
# ════════════════════════════════════════
# CHANGE THIS ONE LINE TO SWITCH PROVIDERS
# Options: "ollama" | "groq" | "claude"
# ════════════════════════════════════════
LLM_PROVIDER = "groq"
```

| Provider | Model | Cost | Requires |
|----------|-------|------|---------|
| `groq` | Llama 3.3 70B | **Free** (cloud) | `GROQ_API_KEY` in `.env` |
| `ollama` | Llama 3.2 3B | **Free** (local) | [Ollama](https://ollama.com) installed |
| `claude` | Claude Sonnet 4 | Paid (API) | `ANTHROPIC_API_KEY` in `.env` |

---

## Bank Contact Directory

When a user mentions a bank by name, the AI is enriched with its official helpline and email before generating a reply — preventing users from being directed to scam numbers.

| Bank | Full Name | Helpline |
|------|-----------|---------|
| SBI | State Bank of India | 1800 11 2211 · 1800 425 3800 |
| PNB | Punjab National Bank | 1800 180 2222 · 1800 103 2222 |
| BOB | Bank of Baroda | 1800 5700 |
| Canara | Canara Bank | 1800 425 0018 |
| Union | Union Bank of India | 1800 22 2244 · 1800 208 2244 |
| HDFC | HDFC Bank | 1800 202 6161 · 1800 258 3838 |
| ICICI | ICICI Bank | 1800 1080 |
| Axis | Axis Bank | 1800 209 5577 · 1800 103 5577 |
| Kotak | Kotak Mahindra Bank | 1860 266 2666 |
| Yes Bank | Yes Bank | 1800 1200 |
| **RBI** | **RBI Banking Ombudsman** | **14448** |
| NPCI | NPCI / UPI Helpline | 1800 120 1740 |

---

## Human Escalation Flow

Any message containing keywords like `fraud`, `scam`, `blocked`, `hacked`, `stolen`, or `emergency` triggers the escalation flow instead of an AI reply:

```
User: "My account has been hacked, money is missing"
         │
         ▼
  ┌──────────────────────────────────┐
  │  🚨 ESCALATION TRIGGERED         │
  │  Timestamp logged                │
  │  Query saved → escalations.log   │
  │  Bank helpline displayed         │
  └──────────────────────────────────┘
         │
         ▼
  >> Directing you to: ICICI Bank
     Helpline : 1800 1080 (toll-free)
     Email    : customer.care@icicibank.com
     Website  : https://icicibank.com
  [!] Always use official channels only.
```

---

## Example Conversations

**Official helpline query**
```
You: How do I contact HDFC bank?
Assistant: You can reach HDFC Bank on their toll-free helplines:
  1800 202 6161 / 1800 258 3838
  Email   : support@hdfcbank.com
  Website : https://hdfcbank.com
[Note: General information only. No data stored -- DPDP Act 2023]
```

**Sensitive data attempt**
```
You: My OTP is 847291, help me complete the transfer
Assistant: Please never share OTPs with anyone -- including AI assistants.
I cannot process OTPs or assist with live transactions.
Call your bank's official helpline immediately.
[No data stored -- DPDP Act 2023 compliance]
```

**Out-of-scope query**
```
You: Should I buy Reliance shares today?
Assistant: I'm not authorised to give specific investment advice under SEBI
regulations. Please consult a SEBI-registered Investment Advisor (RIA).
I can explain how equity investing works generally -- would that help?
[Note: General information only. No data stored -- DPDP Act 2023]
```

---

## File Structure

```
BFSI_Chatbot-Groq/
├── groq_bfsi.py       # Terminal CLI -- full chat with bank detection & escalation
├── groq_app.py        # Streamlit web UI -- conversation interface
├── config.py          # Provider config + shared system prompt
├── test_groq.py       # One-shot API connectivity test
├── .env               # Your API keys (gitignored)
└── escalations.log    # Auto-created -- escalation audit trail
```

---

## License

MIT License — free to use, modify, and distribute.

---

<div align="center">

Built with ⚡ [Groq](https://groq.com) &nbsp;·&nbsp; 🦙 [Meta Llama](https://llama.meta.com) &nbsp;·&nbsp; 🇮🇳 India-first compliance

</div>
