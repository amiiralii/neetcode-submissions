class Solution:
    def evalRPN(self, tokens: List[str]) -> int:
        def operation(opr, num1, num2):
            if opr == "*":
                return num1 * num2
            if opr == "+":
                return num1 + num2
            if opr == "-":
                return num1 - num2
            if opr == "/":
                return num1 / num2
        if len(tokens) == 0:
            return 0
        res = float(tokens[0])
        i = 1
        while len(tokens) > i:
            if tokens[i] in ["+","-","*","/"]:
                res = operation(tokens[i], res, float(tokens[i-1]))
                print(res)
            i += 1
        return int(res)
