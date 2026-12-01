class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def operation(opr, num1, num2):
            num1, num2 = float(num1), float(num2)
            if opr == "*":
                return num1 * num2
            if opr == "+":
                return num1 + num2
            if opr == "-":
                return num1 - num2
            if opr == "/":
                return num1 / num2
            return
        
        def calc(tkn):
            print("tkn:", tkn)
            if len(tkn) == 3:
                return operation(tkn[-1], tkn[-3], tkn[-2])
            if tkn[-1] in ["+", "-", "*", "/"]:
                b = calc(tkn[:-1])
                b.append(tkn[-1])
                print("b:",b)
                print(operation(b[-1], b[-2], b[-3]))
                return operation(b[-1], b[-3], b[-2])
            else:
                a = [calc(tkn[:-1]),tkn[-1]]
                print(a)
                return a
        
        if len(tokens) == 0:
            return 0
        
        return int(calc(tokens))