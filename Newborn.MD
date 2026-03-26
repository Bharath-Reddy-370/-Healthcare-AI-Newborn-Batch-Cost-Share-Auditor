# 🩺 Healthcare AI: Newborn Batch Cost-Share Auditor
### *Automating Revenue Integrity for Rev Codes 171-174*

## 📌 Business Case
In US Healthcare, the first 30 days of a newborn's life require a complex "Cost-Share Link" between the Mother’s profile and the Baby’s claim. 
**The Problem:** Systems frequently fail to sync the Mother’s "Copay Met" status to the Baby's claim for Revenue Codes 171-174, leading to incorrect denials or overpayments.

## 🚀 Solution: Batch AI Auditing
This tool transitions from manual "One-by-One" auditing to a **Batch AI Engine** that cross-references entire claim lists in seconds.

### Key Features:
* **Relational Logic:** Automatically compares Mother's Copay status vs. Baby's Claim status.
* **Pattern Recognition:** Uses a **Random Forest Classifier** to identify "Logic Gaps" that traditional hard-coded rules miss.
* **Batch Reporting:** Generates a professional audit log identifying specific Claim IDs with synchronization discrepancies.

## 🛠️ Tech Stack
* **Language:** Python 3.13 / 3.14
* **AI Libraries:** `Scikit-Learn`, `Pandas`
* **Domain Focus:** Revenue Cycle Management (RCM) & Claims Integrity

---
*Developed by T Bharath - Programmer Analyst (Healthcare IT)*