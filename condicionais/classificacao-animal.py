print("=== JOGO DE CLASSIFICAÇÃO ANIMAL ===")
print("#" * 40)

print("\nPense em um dos animais abaixo e responda com (s/n):")
print("""
- Leão
- Cavalo
- Homem
- Macaco
- Morcego
- Baleia
- Avestruz
- Pinguim
- Pato
- Águia
- Tartaruga
- Cobra
- Crocodilo
""")

# MAMÍFEROS
animal = input("Seu animal é mamífero? (s/n): ").lower()

if animal == 's':

    # QUADRÚPEDES
    animal = input("Seu animal é quadrúpede? (s/n): ").lower()

    if animal == 's':
        animal = input("Seu animal é carnívoro? (s/n): ").lower()

        if animal == 's':
            print("\nSeu animal é o LEÃO")

        elif animal == 'n':
            print("\nSeu animal é o CAVALO")

        else:
            print("\nEscolha inválida.")

    else:
        # BÍPEDES
        animal = input("Seu animal é bípede? (s/n): ").lower()

        if animal == 's':
            animal = input("Seu animal é onívoro? (s/n): ").lower()

            if animal == 's':
                print("\nSeu animal é o HOMEM")

            else:
                animal = input("Seu animal é frutívoro? (s/n): ").lower()

                if animal == 's':
                    print("\nSeu animal é o MACACO")

        elif animal == 'n':

            # VOADORES
            animal = input("Seu animal é voador? (s/n): ").lower()

            if animal == 's':
                print("\nSeu animal é o MORCEGO")

            elif animal == 'n':
                print("\nSeu animal é a BALEIA")

            else:
                print("\nEscolha inválida.")

# AVES
else:
    animal = input("Seu animal é uma ave? (s/n): ").lower()

    if animal == 's':
        animal = input("Seu animal é não voador? (s/n): ").lower()

        if animal == 's':
            animal = input("Seu animal é tropical? (s/n): ").lower()

            if animal == 's':
                print("\nSeu animal é o AVESTRUZ")

            elif animal == 'n':
                print("\nSeu animal é o PINGUIM")

            else:
                print("\nEscolha inválida.")

        elif animal == 'n':
            animal = input("Seu animal é uma ave aquática? (s/n): ").lower()

            if animal == 's':
                print("\nSeu animal é o PATO")

            elif animal == 'n':
                print("\nSeu animal é a ÁGUIA")

            else:
                print("\nEscolha inválida.")

    else:
        # RÉPTEIS
        animal = input("Seu animal é um réptil? (s/n): ").lower()

        if animal == 's':
            animal = input("Seu animal possui casco? (s/n): ").lower()

            if animal == 's':
                print("\nSeu animal é a TARTARUGA")

            else:
                animal = input("Seu animal não possui patas? (s/n): ").lower()

                if animal == 's':
                    print("\nSeu animal é a COBRA")

                elif animal == 'n':
                    print("\nSeu animal é o CROCODILO")

                else:
                    print("\nEscolha inválida.")
