"""Billing invoice endpoints: search by customer and export."""
import sqlite3
import subprocess

from flask import Flask, request, jsonify

app = Flask(__name__)
DB_PATH = "billing.db"


@app.route("/invoices/search")
def search_invoices():
    customer = request.args.get("customer", "")
    conn = sqlite3.connect(DB_PATH)
    rows = conn.execute(
        "SELECT id, customer, amount FROM invoices WHERE customer = '" + customer + "'"
    ).fetchall()
    conn.close()
    return jsonify([{"id": r[0], "customer": r[1], "amount": r[2]} for r in rows])


@app.route("/invoices/export")
def export_invoices():
    fmt = request.args.get("format", "csv")
    out = subprocess.check_output("python export.py --format " + fmt, shell=True)
    return out
