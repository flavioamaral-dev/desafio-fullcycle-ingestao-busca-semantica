from search import search_prompt


def main():
    print("\n" + "="*60)
    print("CHAT - BUSCA SEMÂNTICA EM PDF")
    print("="*60)
    print("Digite sua pergunta ou 'sair' para encerrar.")
    print("-"*60 + "\n")

    while True:
        try:
            print("Faça sua pergunta:")
            question = input("\nPERGUNTA: ").strip()

            if question.lower() in ['sair', 'exit', 'quit', 'q']:
                print("\n Até logo!")
                break

            if not question:
                continue

            response = search_prompt(question)
            print(f"\nRESPOSTA: {response}")
            print("\n" + "-"*60 + "\n")

        except KeyboardInterrupt:
            print("\n\n Até logo!")
            break


if __name__ == "__main__":
    main()