# ---------- Part 1: Variable shadowing ----------
cups_sold = 200  # global variable

def update_sales():
    # Variable shadowing: In the function scope, the globally defined variable gets overshadowed 
    # by the locally scoped variable "cups_sold," having the same name as that of the globally defined variable. 
    # The value 250 is used here because, in Python, the name resolution happens to be done in the local scope first.
    cups_sold = 250  # local variable
    print("Local cups_sold (inside the function):", cups_sold)
    print("Global cups_sold (read with globals()):", globals()["cups_sold"])

update_sales()
print("Global cups_sold (after the function):", cups_sold)

# ---------- Part 2: Lambda and built-in functions ----------
daily_orders = [120, 150, 180, 90, 200]
days = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday"]
PRICE_PER_CUP = 5

daily_revenue = list(map(lambda cups: cups * PRICE_PER_CUP, daily_orders))
highest_sales = max(daily_orders)
busiest_day = days[daily_orders.index(highest_sales)]

print("\nDaily revenue ($):", daily_revenue)
print(f"Total weekly revenue: ${sum(daily_revenue)}")
print(f"Highest daily sales: {highest_sales} cups on {busiest_day}")