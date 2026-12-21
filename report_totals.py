def monthly_totals(invoices):
    totals = {}
    for inv in invoices:
        month = inv["date"][:7]
        if month not in totals:
            totals[month] = 0
        totals[month] = totals[month] + inv["amount"]
    result = []
    for k in totals.keys():
        result.append((k, totals[k]))
    return result


def average_amount(invoices):
    total = 0
    for inv in invoices:
        total += inv["amount"]
    return total / len(invoices)
