from datetime import datetime

student = "Савчак Олег"
group = "КН-230"
city = "Львів"
start = datetime.now()

print(f"{student} | {group} | {city}")
print(f"Початок роботи: {start.strftime('%d.%m.%Y о %H:%M:%S')}")
