'''
1.
<p>Create a program named 'fest_passes.py' with a base class FestPass (holder name) having price() returning ₹500 and perks() returning a short text. Add child classes StudentPass (₹300), AlumniPass (₹800) and VIPPass (₹2000) that override both methods with their own values and perks. Test by creating one object of each class and printing its price and perks.</p>
2.
<p>Add a function print_receipt(pass_obj) to 'fest_passes.py' that prints the holder name, price and perks by calling only pass_obj.price() and pass_obj.perks(). Build a list of 8 passes: 3 StudentPass, 2 AlumniPass, 1 VIPPass and 2 FestPass; print all receipts and the total, which must be ₹5500. Constraint: Do not check the class name with if/elif.</p>
3.
<p>Add one method group_price(self, count=1, discount_percent=0) to FestPass in 'fest_passes.py' that returns price x count after the discount. Test group_price(), group_price(4) and group_price(4, 10) on a StudentPass (₹300, ₹1200, ₹1080) and group_price(2, 25) on an AlumniPass (₹1200). Hint: A second method with the same name silently replaces the first, so use default values instead.</p>
4.
<p>Finish 'fest_passes.py' with a registration menu that asks for holder name, pass type (G, S, A or V), count and discount percent, creates the right object, stores it in a list and prints a per-type total and grand total at the end. Register S x4 with 10%, A x2 with 0% and V x1; the grand total must be ₹4680. Then submit the file. Hint: A dictionary mapping 'S' to StudentPass and so on avoids a long if/elif chain.</p>

'''