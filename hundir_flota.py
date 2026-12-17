
import random

TAM = 10

LISTA_LETRAS = ['A', 'B', 'C', 'D', 'E',
                'F', 'G', 'H', 'I', 'J']

MAP_LETRAS = {
    'A': 0, 'B': 1, 'C': 2, 'D': 3, 'E': 4,
    'F': 5, 'G': 6, 'H': 7, 'I': 8, 'J': 9
}

FLOTA = [4, 3, 3, 2, 2, 2, 1, 1, 1, 1]


def crear_tablero():
    tablero = []

    for i in range(TAM):
        fila = ['-'] * TAM
        tablero.append(fila)

    return tablero


def mostrar_tablero(tablero):
    print('  ', end='')

    for letra in LISTA_LETRAS:
        print(letra, end=' ')

    print()

    for i in range(TAM):
        print(f'{i + 1:2}:', end=' ')

        for j in range(TAM):
            print(tablero[i][j], end=' ')

        print()


def puede_colocar(tablero, i, j, n, vertical):
    for k in range(n):
        if vertical:
            fila = i + k
            columna = j
        else:
            fila = i
            columna = j + k

        for x in range(fila - 1, fila + 2):
            for y in range(columna - 1, columna + 2):
                if 0 <= x < TAM and 0 <= y < TAM:
                    if tablero[x][y] != '-':
                        return False

    return True


def colocar_barco(tablero, n):
    colocado = False

    while not colocado:
        vertical = random.randint(0, 1) == 1

        if vertical:
            i = random.randint(0, TAM - n)
            j = random.randint(0, TAM - 1)
        else:
            i = random.randint(0, TAM - 1)
            j = random.randint(0, TAM - n)

        if puede_colocar(tablero, i, j, n, vertical):
            for k in range(n):
                if vertical:
                    tablero[i + k][j] = 'O'
                else:
                    tablero[i][j + k] = 'O'

            colocado = True


def distribuir_flota(tablero):
    for tamano in FLOTA:
        colocar_barco(tablero, tamano)


def convertir_coordenadas(coordenada):
    coordenada = coordenada.upper()

    if len(coordenada) < 2 or len(coordenada) > 3:
        return None

    letra = coordenada[0]
    numero = coordenada[1:]

    if letra not in MAP_LETRAS or not numero.isdigit():
        return None

    fila = int(numero) - 1
    columna = MAP_LETRAS[letra]

    if fila < 0 or fila >= TAM:
        return None

    return fila, columna


def disparar(tablero, disparos, coordenada):
    posicion = convertir_coordenadas(coordenada)

    if posicion is None:
        print('Coordenada incorrecta. Ejemplo: B3')
        return False

    i, j = posicion

    if disparos[i][j] != '-':
        print('Ya has disparado a esa casilla.')
        return False

    if tablero[i][j] == 'O':
        disparos[i][j] = 'X'
        print('Tocado!!!')
    else:
        disparos[i][j] = '+'
        print('Agua. Has fallado.')

    return True


def disparo_ordenador(pdt, anterior, resultado_anterior):
    opciones = []

    if resultado_anterior == 'T':
        i, j = anterior

        vecinos = [
            (i - 1, j),
            (i + 1, j),
            (i, j - 1),
            (i, j + 1)
        ]

        for posicion in vecinos:
            if posicion in pdt:
                opciones.append(posicion)

    if len(opciones) > 0:
        posicion = random.choice(opciones)
        pdt.remove(posicion)
    else:
        n = len(pdt)
        p = random.randint(0, n - 1)
        posicion = pdt.pop(p)

    return posicion


def main():
    print('Bienvenido a Hundir la Flota!!!')
    print('Voy a distribuir mis barcos...')

    tablero = crear_tablero()
    disparos = crear_tablero()

    distribuir_flota(tablero)

    pdt = []

    for i in range(TAM):
        for j in range(TAM):
            pdt.append((i, j))

    print('Ya está. Podemos empezar:')

    mostrar_tablero(tablero)

    impactos = 0
    impactos_ordenador = 0
    total_barcos = sum(FLOTA)

    anterior = None
    resultado_anterior = 'A'

    while impactos < total_barcos and impactos_ordenador < total_barcos:
        print()
        print('Tu tablero de disparos:')
        mostrar_tablero(disparos)

        coordenada = input('Introduce tu jugada (ej. A5): ')

        if disparar(tablero, disparos, coordenada):
            posicion = convertir_coordenadas(coordenada)

            if disparos[posicion[0]][posicion[1]] == 'X':
                impactos = impactos + 1

            if impactos == total_barcos:
                break

            anterior = disparo_ordenador(
                pdt, anterior, resultado_anterior
            )

            i, j = anterior
            letra = LISTA_LETRAS[j]
            numero = i + 1

            print()
            print('Ahora tiro yo:', letra + str(numero))

            while True:
                resultado_anterior = input(
                    '¿Cómo ha resultado mi disparo '
                    '(A:agua, T:tocado, H:hundido)?: '
                ).upper()

                if resultado_anterior in ['A', 'T', 'H']:
                    break

                print('Introduce A, T o H.')

            if resultado_anterior in ['T', 'H']:
                impactos_ordenador = impactos_ordenador + 1

    print()

    if impactos == total_barcos:
        print('Has hundido toda mi flota!!!')
        print('Has ganado!!!')
    else:
        print('He hundido toda tu flota!!!')
        print('La IA ha ganado!!!')


main()

