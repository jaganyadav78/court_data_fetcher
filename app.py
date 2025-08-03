from flask import Flask, render_template, request

app = Flask(__name__)

@app.route("/", methods=["GET", "POST"])
def index():
    case = None
    error = None
    if request.method == "POST":
        case_type = request.form["case_type"]
        case_number = request.form["case_number"]
        filing_year = request.form["filing_year"]
        captcha = request.form["captcha"]
        # Only show result for the real case, else show "No record found"
        if case_type.strip() == "P.C.R." and case_number.strip() == "143" and filing_year.strip() == "2023":
            case = {
                "parties": "NUTRIKRAFT INDIA PRIVATE LIMITED vs SOHAN FEED CENTRE",
                "filing_date": "2023-01-01",
                "next_hearing": "2024-08-10",
                "latest_order_url": "https://example.com/order.pdf",
                "result": "Sample result for P.C.R. 143/2023"
            }
        else:
            case = {
                "parties": "No record found.",
                "filing_date": "-",
                "next_hearing": "-",
                "latest_order_url": "#",
                "result": "No record found for the entered details."
            }
    return render_template("index.html", case=case, error=error)

if __name__ == "__main__":
    app.run(debug=True)