def calculator(expression: str):

    try:
        result = eval(expression)
        return str(result)

    except:
        return "Invalid math expression"