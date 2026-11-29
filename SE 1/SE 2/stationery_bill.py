"""
Name: Tanu Patel
Date: 2026-11-29
Shop: Tanu Stationery Mart
"""

notebook_qty = 5
notebook_rate = 62
pen_box_qty = 2
pen_box_rate = 148
file_qty = 1
file_rate = 165

# Amount for notebooks
print("Notebook amount:", notebook_qty * notebook_rate)

# Amount for pen boxes
print("Pen box amount:", pen_box_qty * pen_box_rate)

# Amount for files
print("File amount:", file_qty * file_rate)



subtotal = notebook_qty * notebook_rate + pen_box_qty * pen_box_rate + file_qty * file_rate
discount_rate = 0.05
discount_amount = subtotal * discount_rate
gst_rate = 0.05
final_bill = (subtotal - discount_amount) * (1 + gst_rate)

print("Subtotal:", subtotal)
print("Discount rate:", discount_rate)
print("Discount amount:", discount_amount)
print("GST rate:", gst_rate)
print("Final bill:", final_bill)

# Change the notebook rate and recalculate
notebook_rate = 64
subtotal = notebook_qty * notebook_rate + pen_box_qty * pen_box_rate + file_qty * file_rate
discount_amount = subtotal * discount_rate
final_bill = (subtotal - discount_amount) * (1 + gst_rate)
print("Final bill after rate change:", final_bill)

# Dynamic typing: same variable, different kind of value
bill_status = 0
print("Bill status:", bill_status)
bill_status = "PAID"
print("Bill status:", bill_status)