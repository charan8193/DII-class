

def differentiate(expr):
    expr = expr.replace(" ", "")
    
    result = []

    i = 0
    while i < len(expr):

        # CASE 1: Handle ( ... )^n
        if expr[i] == "(":
            end = expr.index(")", i)

            # Ensure ( ... )^n
            if end + 1 < len(expr) and expr[end + 1] == "^":

                inside = expr[i+1:end]

                # Extract power properly
                j = end + 2
                power_str = ""
                while j < len(expr) and expr[j].isdigit():
                    power_str += expr[j]
                    j += 1

                power = int(power_str)

                # Differentiate inside (ax+b only)
                inside_parts = inside.replace("-", "+-").split("+")
                a = None

                for ax in inside_parts:
                    if "x" in ax:
                        coeff = ax.split("x")[0]

                        if coeff == "":
                            a = 1
                        elif coeff == "-":
                            a = -1
                        else:
                            a = int(coeff)
                        break

                if a is None:
                    result.append("0")
                else:
                    result.append(f"{a*power}({inside})^{power-1}")

                i = j
                continue
        i += 1

    # CASE 2: Handle normal polynomial
    expr = expr.replace("-", "+-")
    terms = expr.split("+")

    for term in terms:
        term = term.strip()

        if term == "" or "(" in term:
            continue

        # x^n
        if "x^" in term:
            parts = term.split("x^")

            if parts[0] in ("", "+"):
                coeff = 1
            elif parts[0] == "-":
                coeff = -1
            else:
                coeff = int(parts[0])

            power = int(parts[1])

            new_coeff = coeff * power
            new_power = power - 1

            if new_power == 1:
                result.append(f"{new_coeff}x")
            elif new_power == 0:
                result.append(f"{new_coeff}")
            else:
                result.append(f"{new_coeff}x^{new_power}")

        # x
        elif "x" in term:
            if term == "x":
                result.append("1")
            elif term == "-x":
                result.append("-1")
            else:
                coeff = int(term.replace("x", ""))
                result.append(f"{coeff}")

        # constant
        else:
            result.append("0")

    # Final formatting
    return " + ".join(result).replace("+ -", "- ")
    

# Run
expression = input("Enter expression: ")
print("Derivative:", differentiate(expression))


