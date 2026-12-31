# LOCAL-LENS
**Local Lens – *Asli Jagah, Local Se***

* **Event:** Dunesday Hackathon
* **Track:** Track 2: *Arrakis Pulse – The Spice & Sand Protocol*
* **Sub-Challenge Addressed:** Fraud & Suspicious Transaction Detection

---

## Problem Statement
First-time travelers frequently overpay due to commission-driven travel agencies, hidden markups, and misleading tourist recommendations, while also missing strict local deadlines and rules.

## Solution
Local Lens is a community-verified travel companion that:
- Detects commission-driven overpricing by comparing quoted prices against fair local baselines.
- Optimizes itineraries by comparing **Agency routes vs. Local routes**.
- Alerts travelers about closing deadlines, crowd levels, and local rules.

*How it fits Arrakis Pulse:* Just as *Arrakis Pulse* monitors resource flows and flags suspicious transactions, Local Lens analyzes real-world tourist quotes against crowdsourced fair-price benchmarks to catch overpricing, hidden commissions, and predatory local markups.

---

## Core Features (3-Toggle Architecture)
1. **Explore:** Discover authentic, offbeat destinations with verified local context—cutting through tourist hype and middleman commissions.
2. **Price Check:** Compare quoted fares/prices against transparent fair-value and off-season benchmarks (e.g., flagging an inflated ₹4,500 Poovar Island boat quote against a ₹1,800 fair / ₹1,500 off-season benchmark).
3. **Report:** Crowdsourced overpricing and scam reporting tool that continuously updates local anomaly thresholds.

---

## How to Run / Demo
- **Interactive Prototype (Figma Make):** [Local-Lens Interactive App](https://www.figma.com/make/rXyBivQgeh52uqTXlyAHcR/Local-Travel-App?t=1GqbkkfjCPPo7Yv9-1)
- **Core Logic:** See `price_checker.py` for the anomaly detection logic that flags inflated tourist quotes.
- **Source Code Repository:** [LOCAL-LENS on GitHub](https://github.com/connectsejal297-ux/LOCAL-LENS)
-  - **Demo Video (17s Walkthrough):** [Watch Local-Lens Demo](https://github.com/connectsejal297-ux/LOCAL-LENS/blob/main/Recording%202026-12-31%20203328.mp4)

---

## Tech Stack
- **UI/UX Prototype:** Figma Make (4-screen mobile flow with live toggling across Explore, Price Check, and Report)
- **Core Logic:** Python (`price_checker.py` for price anomaly detection)
- **Dataset (MVP):** JSON (Simulated Kerala/Munnar fair-price dataset)

---

## Future Scope & Scalability
- **Live Backend & Database:** Migrate the simulated JSON dataset to a live database (e.g., Firebase / PostgreSQL) for real-time community pricing updates.
- **ML Anomaly Detection:** Train lightweight outlier detection on reported quotes to auto-flag sudden seasonal or scam price spikes.
- **Geo-Verification:** Add optional GPS/receipt tagging on *Report* submissions to reduce spam and verify local guides.
