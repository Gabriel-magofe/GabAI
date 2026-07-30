from ai import perguntar

while True:
    mensagem = input("Você: ")

    if mensagem.lower() == "sair":
        print("GabAI: Até mais!")
        break

    resposta= perguntar(mensagem)
    print(f"\n\nGabAI: {resposta}\n\n")