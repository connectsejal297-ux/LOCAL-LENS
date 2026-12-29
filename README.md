# LOCAL-LENS
# Local Lens – Asli Jagah, Local Se
**Track:** Track 2: Arrakis Pulse – The Spice & Sand Protocol

## Problem Statement
First-time travelers frequently overpay due to commission-driven travel agencies, hidden markups, and misleading tourist recommendations, while also missing strict local deadlines and rules.

## Solution
Local Lens is a community-verified travel companion that:
- Detects commission-driven overpricing by comparing quoted prices against fair local baselines.
- Optimizes itineraries by comparing Agency routes vs. Local routes.
- Alerts travelers about closing deadlines, crowd levels, and local rules.

## How to Run / Demo
- **Interactive Prototype:** https://www.figma.com/make/rXyBivQgeh52uqTXlyAHcR/Local-Travel-App?t=1GqbkkfjCPPo7Yv9-1
- **Core Logic:** See `price_checker.py` for the anomaly detection logic that flags inflated tourist quotes.

## Tech Stack
- Figma Make (UI Prototype)
- Python (Price anomaly detection logic)
- JSON (Simulated Kerala/Munnar fair-price dataset)
