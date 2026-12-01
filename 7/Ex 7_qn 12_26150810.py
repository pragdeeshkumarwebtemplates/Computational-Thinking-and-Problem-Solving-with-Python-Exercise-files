f1 = open("environment.txt", "r")
f2 = open("environment_alerts.txt", "w")

lines = f1.readlines()
f1.close()

water_kw = ["rainfall", "flooding", "lake", "water"]
air_kw = ["air", "pollution", "smoke"]
waste_kw = ["plastic", "waste", "garbage"]
positive_kw = ["improved", "cleanup", "planting", "reduced"]

water_count = 0
air_count = 0
waste_count = 0
positive_count = 0

alert_lines = []

for line in lines:
    report = line.strip()
    if not report:
        continue
        
    report_lower = report.lower()
    categories = []
    
    has_water = any(k in report_lower for k in water_kw)
    has_air = any(k in report_lower for k in air_kw)
    has_waste = any(k in report_lower for k in waste_kw)
    has_positive = any(k in report_lower for k in positive_kw)
    
    if has_water:
        categories.append("Water Issues")
        water_count += 1
    if has_air:
        categories.append("Air Issues")
        air_count += 1
    if has_waste:
        categories.append("Waste Issues")
        waste_count += 1
    if has_positive:
        categories.append("Positive Environmental Action")
        positive_count += 1
        
    cat_str = ", ".join(categories) if categories else "None"
    print(f"Report: {report} | Categories: {cat_str}")
    
    if has_water or has_air or has_waste:
        alert_lines.append(f"{report}\n")

f2.writelines(alert_lines)
f2.close()

print("\n--- Environmental Report Summary ---")
print(f"Water Issues: {water_count}")
print(f"Air Issues: {air_count}")
print(f"Waste Issues: {waste_count}")
print(f"Positive Environmental Action: {positive_count}")
