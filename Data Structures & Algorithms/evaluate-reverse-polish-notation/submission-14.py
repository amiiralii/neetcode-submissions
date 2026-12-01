class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def operation(opr, num1, num2):
            num1, num2 = int(num1), int(num2)
            if opr == "*":
                return num1 * num2
            if opr == "+":
                return num1 + num2
            if opr == "-":
                return num1 - num2
            if opr == "/":
                return int(num1 / num2)
            return
        
        def calc(tkn):
            print("tkn:", tkn)
            if len(tkn) == 3:
                return operation(tkn[-1], tkn[-3], tkn[-2])
            if tkn[-1] in ["+", "-", "*", "/"]:
                if tkn[-2] not in ["+", "-", "*", "/"] and tkn[-3] not in ["+", "-", "*", "/"]:
                    b = tkn[:-3]
                    print(b)
                    b.append(operation(tkn[-1], tkn[-3], tkn[-2]))
                    return b
                else:
                    b = calc(tkn[:-1])
                    b.append(tkn[-1])
                    print("b:",b)
                    print(operation(b[-1], b[-3], b[-2]))
                    return calc(b)
            else:
                a = calc(tkn[:-1])
                if type(a) != list:
                    a = [a]
                a.append(tkn[-1])
                print(a)
                return a
        
        if len(tokens) == 0:
            return 0
        if len(tokens) == 1:
            return tokens[-1]
        
        
        return int(calc(tokens))