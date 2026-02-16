expr = input("Enter expression (eg 2+2/2): ").replace(" ", "")

# Tokenization 
tokens = []
num = ""

for ch in expr:
    if ch.isdigit() or ch == ".":
        num += ch
    else:
        tokens.append(float(num))
        tokens.append(ch)
        num = ""

tokens.append(float(num))

# Devision and Multiplication
i = 0
while i < len(tokens):
    if tokens[i] in ("*", "/"):
        a = tokens[i - 1]
        b = tokens[i + 1]
        value = a * b if tokens[i] == "*" else a / b
        tokens[i - 1:i + 2] = [value]
        i -= 1
    else:
        i += 1

# Addition and Sunstruction
result = tokens[0]
i = 1
while i < len(tokens):
    result = result + tokens[i + 1] if tokens[i] == "+" else result - tokens[i + 1]
    i += 2

# Output
result = int(result) if result.is_integer() else result

print(f"{expr} = {result}")
