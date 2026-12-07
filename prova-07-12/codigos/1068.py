# 1068 - Balanço de Parênteses I
# Assunto: pilha.
# Cada "(" é empilhado e cada ")" desempilha o seu par. Está correta se
# nenhum ")" aparecer com a pilha vazia e se não sobrar nada no fim.
# Lê até o fim do arquivo (EOF).
while True:
    try:
        expressao = input()

        pilha = []
        correta = True

        for caractere in expressao:

            # Abre parêntese: empilha
            if caractere == '(':
                pilha.append(caractere)

            elif caractere == ')':

                # Fechou sem ter aberto: já está incorreta
                if len(pilha) == 0:
                    correta = False
                    break

                pilha.pop()

        # Se sobrou "(" na pilha, algum parêntese foi aberto e nunca fechado
        if correta and len(pilha) == 0:
            print("correct")
        else:
            print("incorrect")

    # input() lança EOFError quando a entrada acaba
    except EOFError:
        break