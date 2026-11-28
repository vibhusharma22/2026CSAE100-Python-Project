# Retail Expiry Management & Auto-Discount Engine

**Course:** Computational Thinking and Programming (`2026CSAE100`) — Odd Semester 2026–27  
**Institution:** Bennett University (School of Computer Science Engineering and Technology)  
**Submission:** Milestone 2 Collaborative Python Project

---

## Overview
Grocery stores and supermarkets often lose money and waste food when perishable products expire unnoticed on shelves. This command-line Python application tracks perishable retail inventory in a CSV file (`products.csv`), calculates remaining shelf life dynamically against today's date, classifies items into urgency tiers, and automatically applies tiered markdown discounts to near-expiry products.

## Key Features
- **Persistent CSV Inventory (`products.csv`):** Stores product name, quantity, expiry date (`DD-MM-YYYY`), and base price across sessions with automatic header initialization.
- **Dynamic Shelf-Life Calculation:** Uses Python's `datetime` module to compute exact remaining days (`expiry_date - today`).
- **Automated 5-Tier Discount Engine:** Categorizes items and calculates discounted final prices automatically.
- **Defensive CLI & Mid-Entry Cancellation:** Validates non-empty text, positive numbers, and valid calendar dates, and lets users type `q` or `cancel` at any prompt to abort safely.

## Tiered Expiry & Discount Rules

| Remaining Shelf Life | Status | Discount | Action / Pricing Formula |
| :--- | :--- | :---: | :--- |
| `< 0 days` | `EXPIRED` | `0%` | Remove from shelf immediately |
| `0 days` | `EXPIRES TODAY` | `0%` | Final clearance check / remove at close |
| `1–5 days` | `CRITICAL` | `50%` | `final_price = round(price * 0.50, 2)` |
| `6–15 days` | `NEAR EXPIRY` | `20%` | `final_price = round(price * 0.80, 2)` |
| `> 15 days` | `SAFE` | `0%` | Retain standard retail price |

## Project Structure

```text
2026CSAE100-Python-Project/
├── main.py                    # Interactive CLI menu, input validation, and report formatting
├── expiry_discount.py         # Date parsing, remaining-days arithmetic, and discount rules
├── storage.py                 # CSV persistence layer (save_product, read_products)
├── products.csv               # Local inventory data file (auto-created on first save)
├── test_expiry_discount.py    # Unit tests using Python's unittest module
└── README.md                  # Project documentation
