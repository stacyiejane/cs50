def calc_total(minutes, days=5):
    total = minutes * days    # 'total' is local to this function
    return total              # hands the number back to the caller

def format_hours(total_minutes):
    hours = total_minutes / 60
    return f"{hours:.1f} hours"

# Use default days=5 for French, and override days=6 for Python
french_mins = calc_total(60)
python_mins = calc_total(90, 6)

print("French weekly:", format_hours(french_mins))
print("Python weekly:", format_hours(python_mins))
fr_daily = int(input("French minutes per day: "))
py_daily = int(input("Python minutes per day: "))
py_days = int(input("How many Python days this week? "))

french_mins = calc_total(fr_daily)          # uses default days=5
python_mins = calc_total(py_daily, py_days) # uses your custom days

print("French weekly:", format_hours(french_mins))
print("Python weekly:", format_hours(python_mins))