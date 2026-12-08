# NEXORA AI v2.0 - By Emmanuel Success
print("Welcome to NEXORA AI")
print("1. SQL Generator")
print("2. Data Cleaner")
print("3. Prompt Evaluator")
pick = input("Pick 1-3: ")
if pick == "1":
    table = input("Table name: ")
    city = input("City: ")
    print(f"SELECT * FROM {table} WHERE city = '{city}';")
elif pick == "2":
    data = input("Enter names: ")
    print([name.strip().title() for name in data.split(",")])
elif pick == "3":
    prompt = input("Enter prompt: ")
    print("Score:", len(prompt)//10, "/3 - Add example to improve")
else:
    print("Pick 1-3 only")
