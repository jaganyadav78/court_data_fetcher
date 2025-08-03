

---

# Court Data Fetcher & Mini-Dashboard

A simple web app to fetch and display Indian court case data for the Bengaluru District Court.

---

## Court Chosen

**Bengaluru District Court**  
[https://bengaluru.dcourts.gov.in/case-status-search-by-case-number/](https://bengaluru.dcourts.gov.in/case-status-search-by-case-number/)

---

## Tech Stack

- Python 3
- Flask (web framework)
- Bootstrap (for UI)

---

## Features

- Simple form to enter Case Type, Case Number, Filing Year, and Captcha.
- Button to open the official court website to view the CAPTCHA.
- Displays case details (parties, filing date, next hearing, latest order) for a sample case.
- User-friendly error messages for invalid case numbers or missing data.

---

## CAPTCHA Strategy

> **Manual entry:**  
> The user must open the official Bengaluru District Court website, view the CAPTCHA, and enter the answer in this form.  
> This is a legal and ethical approach, as automated CAPTCHA bypass is not permitted by the court’s terms of use.

---

## Mock Backend

Due to strict CAPTCHA and anti-bot measures on the court website, this demo uses a **mocked backend**.  
- The app returns a sample result for the real case:  
  - Case Type: `P.C.R.`
  - Case Number: `143`
  - Filing Year: `2023`
- For any other input, it shows “No record found.”

---

## Setup Steps

1. **Install Flask:**
   ```bash
   pip install flask
   ```
2. **Run the app:**
   ```bash
   python app.py
   ```
3. **Open your browser and go to:**  
   [http://127.0.0.1:5000/](http://127.0.0.1:5000/)

---

## How to Use

1. Click the link to open the official court website and view the CAPTCHA.
2. Enter the case details and the CAPTCHA answer in the form.
3. Click **Fetch Case** to see the result.

---

## Demo Video

*(Attach your screen recording here)*

---

## Notes

- The backend is mocked for demo due to court site restrictions.
- The UI/UX and flow are as per requirements.
- No hard-coded secrets.
- All scraping is done legally and ethically (manual CAPTCHA entry).

---

## License

MIT License

---
