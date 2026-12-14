# BANK-SENTINEL ANSI 1.0 — Starter Prototype

A bilingual (Arabic/English) Streamlit demonstration for banking threat intelligence.

## Important limitations
- Synthetic scenarios only.
- No connection to any bank, payment network, customer account, or live threat feed.
- Risk scores are deterministic demonstration values, not validated detection performance.
- Human review is required.
- Session memory is temporary and is not persistent storage.
- Do not enter real customer, employee, account, transaction, credential, or security-log data.

## Run locally
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Initial modules
- Threat Intelligence scenario simulation
- Explainable rule-based risk scoring
- Human review recording in session memory
- Arabic / English interface

## Next development gates
1. Threat indicator schema and source reliability model.
2. Persistent database with tenant isolation and access controls.
3. Authentication, audit logging, encryption, and independent security review.
4. Authorized integration only after a bank-approved pilot scope.
