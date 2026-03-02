
#Algorithme Shunting-yard
def shunting_yard(expression):
    output_queue = []
    operateur_stack = []
    precedence = {'+': 1, '-': 1, '*': 2, '/': 2}

    for token in expression.split():
        if token.isnumeric():
            output_queue.append(token)
        elif token in precedence:
            while (operateur_stack and operateur_stack[-1] in precedence and
                   precedence[operateur_stack[-1]] >= precedence[token]):
                output_queue.append(operateur_stack.pop())
            operateur_stack.append(token)
        elif token == '(':
            operateur_stack.append(token)
        elif token == ')':
            while operateur_stack and operateur_stack[-1] != '(':
                output_queue.append(operateur_stack.pop())
            operateur_stack.pop()  # Pop the '('

            while operateur_stack and operateur_stack[-1] in precedence:
                output_queue.append(operateur_stack.pop())
    while operateur_stack:
        output_queue.append(operateur_stack.pop())
    return ' '.join(output_queue)

    def tokenize(expression: str) -> list:
        tokens = []
        nombre_courant = ''
        for char in expression:
            if char.isdigit():
                nombre_courant += char
            else:
                if nombre_courant:
                    tokens.append(nombre_courant)
                    nombre_courant = ''
                if char in '+-*/()':
                    tokens.append(char)
        if nombre in ('', '-', '+', '*', '/'):
            raise ValueError("Expression invalide : nombre manquant")
            if nombre_courant:
                tokens.append(nombre_courant)
                previous_token = tokens[-1] if tokens else None
                if previous_token in ('+', '-', '*', '/'):
                    raise ValueError("Expression invalide : opérateur manquant")
                    

        


        return tokens


        
        



#Exemple d'utilisation
expression = "3 + 4 * 2 / ( 1 - 5 )"
print(shunting_yard(expression))  # Output: "3 4 2 * 1 5 - / +" 


               


