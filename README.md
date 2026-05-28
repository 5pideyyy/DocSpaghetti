# DocSpaghetti
An AI-powered DevSecOps static analysis tool that instantly maps legacy code architecture and audits business logic. 
# 🍝 DocSpaghetti

**Live Demo:** https://docspaghetti.netlify.app/

## 🫥 Project Introduction
DocSpaghetti is an AI-powered static analysis and architectural mapping tool built for the [Insert Hackathon Name] hackathon. 

Legacy code comprehension is the single most expensive bottleneck in software engineering. DocSpaghetti solves this by allowing developers to drag and drop complex, undocumented files and instantly receive a structured blueprint of the system's data flow, alongside a rigorous DevSecOps audit.

## 📝 Core Features
*   **Instant Architectural Mapping:** Converts raw code into cross-file system blueprints.
*   **Business Logic Auditing:** Detects logical flaws (e.g., negative value exploits, hardcoded secrets) rather than just syntax errors.
*   **Strict JSON Pipeline:** Built on a deterministic data pipeline enforcing a strict JSON schema via the Gemini API to prevent React DOM crashes.
*   **Markdown Export:** One-click export to `.md` for instant GitHub/Notion documentation integration.

## ⛏️ Tech Stack
*   **Frontend UI:** React.js, Tailwind CSS, Lucide Icons
*   **Intelligence Engine:** Google Gemini 2.5 Flash API (Strict JSON mode)
*   **Deployment:** Netlify (Serverless)

## 🧑‍💻 Getting Started (Local Setup)
If you want to run the data pipeline locally:

1. Clone the repository:
```bash
   git clone [https://github.com/YOUR_USERNAME/DocSpaghetti.git](https://github.com/YOUR_USERNAME/DocSpaghetti.git)
