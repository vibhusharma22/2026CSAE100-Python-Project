# Retail Expiry Management & Auto-Discount Engine

**Course:** Computational Thinking and Programming (`2026CSAE100`) — Odd Semester 2026–27  
**Institution:** Bennett University (School of Computer Science Engineering and Technology)  
**Batch / Section:** Batch 67 & 68 | Section S34  
**Submission:** Milestone 2 Collaborative Python Project

---

## Overview
Grocery stores and supermarkets lose revenue and generate avoidable food waste when perishable items expire unnoticed on shelves. This command-line Python application tracks perishable retail inventory in a persistent CSV file (`products.csv`), calculates remaining shelf life dynamically against today's date, classifies items into five urgency tiers, and automatically applies tiered markdown discounts to near-expiry products.

## Key Features
- **Persistent CSV Inventory (`products.csv`):** Stores product name, stock quantity, expiry date (`DD-MM-YYYY`), and base price across sessions with automatic CSV header initialization.
- **Dynamic Shelf-Life Calculation:** Uses Python's `datetime` module to compute exact remaining days (`expiry_date - today`).
- **Automated 5-Tier Discount Engine:** Categorizes products by urgency and calculates discounted final prices automatically.
- **Fault-Tolerant CLI & Mid-Entry Cancellation:** Validates non-empty names, positive numbers, and valid calendar dates, and allows users to type `q` or `cancel` at any prompt to abort safely back to the main menu.

## Tiered Expiry & Discount Rules

| Remaining Shelf Life | Status | Discount | Action / Pricing Formula |
| :--- | :--- | :---: | :--- |
| `< 0 days` | `EXPIRED` | `0%` | Remove from shelf immediately |
| `0 days` | `EXPIRES TODAY` | `0%` | Final clearance check / remove at close |
| `1–5 days` | `CRITICAL` | `50%` | `final_price = round(price * 0.50, 2)` |
| `6–15 days` | `NEAR EXPIRY` | `20%` | `final_price = round(price * 0.80, 2)` |
| `> 15 days` | `SAFE` | `0%` | Retain standard retail price |

## Project Structure

    2026CSAE100-Python-Project/
    ├── main.py                # Interactive CLI menu, input validation, and formatted reports
    ├── expiry_discount.py     # Date parsing, remaining-days calculation, and discount engine
    ├── storage.py             # CSV persistence layer (save_product, read_products)
    ├── products.csv           # Local inventory data file (auto-created on first save)
    └── README.md              # Project documentation

## How to Run

1. **Clone the repository:**

       git clone https://github.com/vibhusharma22/2026CSAE100-Python-Project.git
       cd 2026CSAE100-Python-Project

2. **Run the application** (uses Python 3 standard library only — no external packages required):

       python main.py

## Menu Options
1. **Add Product:** Enter product name, stock quantity, expiry date (`DD-MM-YYYY`), and base price (or type `q` / `cancel` at any prompt to abort).
2. **View Inventory:** Displays all saved records from `products.csv`.
3. **Check Expiry & Discounts:** Evaluates all stored products and displays remaining days, urgency status, discount percentage, and final discounted price.
4. **Exit:** Closes the application cleanly.

---

## Team Members & Individual Roles

| Student Name | Enrollment No. | Module Ownership | Profiles |
| :--- | :--- | :--- | :--- |
| **Vibhu Sharma** | `S26CSEU2368` | `main.py` (Architecture, Input Validation & Integration) | [GitHub](https://github.com/vibhusharma22) \| [LinkedIn](https://www.linkedin.com/in/vibhu-sharma223/) |
| **Devang Sapate** | `S26CSEU2416` | `expiry_discount.py` (Shelf-Life Math & Discount Engine) | [GitHub](https://github.com/DevangSapate) \| [LinkedIn](https://www.linkedin.com/in/devang-sapate-8b2417429/) |
| **Hemant Yadav** | `S26CSEU2422` | `main.py` (CLI Menu Loop, Prompts & Report Formatting) | [GitHub](https://github.com/HemantYadav-12) \| [LinkedIn](https://www.linkedin.com/in/hemant-yadav-a899a4452/) |
| **Uday Jawa** | `S26CSEU2365` | `storage.py` (CSV File Persistence & Type Conversion) | [GitHub](https://github.com/udayjawa26-creator) \| [LinkedIn](https://www.linkedin.com/in/uday-jawa-4b99b0452/) |

### Detailed Role Breakdown

- **Vibhu Sharma (`S26CSEU2368`) — System Architecture, Input Validation & Integration (`main.py`):**
  - Designed the overall 3-module project structure (`main.py`, `expiry_discount.py`, `storage.py`) with zero circular dependencies.
  - Built defensive CLI input validation functions (`prompt_non_empty_string`, `prompt_positive_int`, `prompt_positive_float`, `prompt_expiry_date`) to prevent runtime crashes from invalid inputs.
  - Implemented the `q` / `cancel` mid-entry abort mechanism and standardized `DD-MM-YYYY` date validation across the application.
  - Integrated the CLI, CSV storage layer, and discount engine end-to-end and maintained the project repository.

- **Devang Sapate (`S26CSEU2416`) — Expiry Calculation & Tiered Discount Engine (`expiry_discount.py`):**
  - Implemented string-to-date conversion (`convert_expiry_date`) using `datetime.strptime`.
  - Built the remaining shelf-life calculation logic (`calculate_remaining_days`) comparing product expiry dates against `datetime.date.today()`.
  - Developed the 5-tier expiry classification (`EXPIRED`, `EXPIRES TODAY`, `CRITICAL`, `NEAR EXPIRY`, `SAFE`) and automated markdown pricing formulas (`50%` off for 1–5 days, `20%` off for 6–15 days) inside `process_product`.

- **Hemant Yadav (`S26CSEU2422`) — Interactive CLI Menu & Terminal Report Formatting (`main.py`):**
  - Designed the 4-option interactive command-line menu loop (`display_menu`, `get_menu_choice`) and step-by-step product entry prompt workflow.
  - Built the formatted terminal display tables for **View Inventory** (Option 2) and **Check Expiry & Discounts** (Option 3), including clean empty-inventory handling.

- **Uday Jawa (`S26CSEU2365`) — CSV Data Persistence Layer (`storage.py`):**
  - Implemented persistent CSV read/write operations (`save_product`, `read_products`) backed by `products.csv`.
  - Added automatic CSV header initialization (`name,quantity,expiry_date,price`) whenever `products.csv` is missing or empty.
  - Built blank-row skipping and numeric type conversion (`int` for quantity, `float` for price) so stored records pass cleanly into the discount engine.
