import random

palabras = [
    "banano", "fresa", "mora", "cerezas", "manzana",
    "naranja", "mandarina", "melon", "sandia",
    "pera", "uvas", "maracuya", "piña",
    "durazno", "papaya", "granadilla", "kiwi"
]
reiniciarJuego= False

while reiniciarJuego==False:
    intentos = 10
    arregloPalabraUsuario = []
    arregloPalabra = []

    palabraAleatoria = random.choice(palabras)

    for letra in palabraAleatoria:
        arregloPalabra.append(letra)
        arregloPalabraUsuario.append("_")


    print("Palabra:", arregloPalabraUsuario)

    while intentos > 0 and arregloPalabraUsuario != arregloPalabra:
        letraUsuario = input("Ingrese una letra: ").lower()

        if len(letraUsuario) !=1:
            print("Ingrese una sola letra")
            intentos -= 1

        if letraUsuario in arregloPalabraUsuario:
            intentos -= 1
            print("Letra repetida, te quedan", intentos, "intentos")

        elif letraUsuario in arregloPalabra:
            indices = [i for i, l in enumerate(arregloPalabra) if l == letraUsuario]
            for i in indices:
                arregloPalabraUsuario[i] = letraUsuario
            print("Letra correcta")
            print(arregloPalabraUsuario)
        else:
            intentos -= 1
            print("Letra incorrecta, te quedan", intentos, "intentos")

    if arregloPalabraUsuario == arregloPalabra:
        print("🎉 Felicidades, haz ganado")
    else:
        print("💀 Haz perdido. La palabra era:", palabraAleatoria)
    
    reiniciarJuego=str(input("¿Deseas reiniciar el juego? (si/no): ")).lower()
    if(reiniciarJuego=="no"):
        reiniciarJuego=True
    else:
        reiniciarJuego=False





    

    
    

