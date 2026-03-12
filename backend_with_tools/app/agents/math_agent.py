from app.tools.calculator_tool import calculator

def math_agent(question):

    if any(x in question for x in ["+", "-", "*", "/"]):
        return calculator(question)

    return None