import sqlite3

from flask import Flask, request

app = Flask(__name__)


@app.route("/refunds/<order_id>", methods=["POST"])
def refund(order_id):
    amount = request.form["amount"]
    conn = sqlite3.connect("shop.db")
    conn.execute("UPDATE orders SET refunded = refunded + " + amount + " WHERE id = " + order_id)
    conn.commit()
    return "ok"
