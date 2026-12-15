'''
1.
<p>Create a project folder 'hardware_billing' containing a package folder 'hardware_shop' (with an empty '__init__.py') and a module 'pricing.py' with gst_amount(amount, rate=18), boxes_needed(quantity, box_size) using math.ceil, and round_down_to_five(amount) using math.floor. Test them from 'test_pricing.py' in 'hardware_billing': gst_amount(1000) gives 180, boxes_needed(120, 50) gives 3, round_down_to_five(1237) gives 1235. Hint: A file named math.py in your folder would hide Python's own math module.</p>
2.
<p>Add a module 'stock.py' inside 'hardware_shop' with a dictionary of 8 invented hardware items (quantity in boxes and price in ₹ per box), a function check_stock(item), and reduce_stock(item, qty) that raises your own OutOfStockError, defined in 'stock.py', for an unknown item or a quantity above what is available. Test from 'test_stock.py' using `import hardware_shop.stock as stock`, including one failing request.</p>
3.
<p>Add a module 'bill_numbers.py' inside 'hardware_shop' with a function new_bill_number() that returns text like HW-4821, built with random.randint(1000, 9999), and never repeats a number during one run. Test it in 'test_bills.py' by calling it 20 times and printing 'Duplicates: 0' only if all 20 numbers are different. Hint: Keep a list at module level; it stays alive as long as the program runs.</p>
4.
<p>Finish the project with 'shop_app.py' in 'hardware_billing' that bills 3 customers using three import styles: `import hardware_shop.pricing as pricing`, `from hardware_shop.stock import reduce_stock, OutOfStockError` and `from hardware_shop import new_bill_number` (add that last import line to '__init__.py'). Each bill shows number, boxes, GST and a total rounded down to a multiple of 5; one customer must ask for more than the stock and see a clear message. Submit the folder 'hardware_billing'.</p>

'''