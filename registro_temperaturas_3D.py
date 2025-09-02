# archivo: registro_temperaturas_3D.py
ciudades = ["Guayaquil", "Quito", "Cuenca"]
dias = ["Lunes","Martes","Miércoles","Jueves","Viernes","Sábado","Domingo"]
semanas = 2

# temperaturas[ciudad][semana][dia]
temperaturas = [
    [   # Guayaquil (ciudad 0)
        [29.5, 30.1, 30.8, 31.0, 30.2, 29.7, 28.9],  # semana 1
        [29.2, 30.0, 31.3, 31.5, 30.7, 29.9, 28.5],  # semana 2
    ],
    [   # Quito (ciudad 1)
        [14.2, 15.0, 14.8, 15.3, 14.7, 14.4, 13.9],
        [14.5, 15.1, 14.9, 15.2, 14.8, 14.6, 14.0],
    ],
    [   # Cuenca (ciudad 2)
        [16.0, 16.5, 16.2, 16.8, 16.1, 15.9, 15.5],
        [16.2, 16.6, 16.3, 16.9, 16.2, 16.0, 15.6],
    ],
]

def calcular_promedios(temps, nombres_ciudades, num_semanas):
    resultados = {}
    for i_ciudad, nombre_ciudad in enumerate(nombres_ciudades):
        for i_semana in range(num_semanas):
            suma = 0
            contador = 0
            for i_dia in range(len(dias)):
                suma += temps[i_ciudad][i_semana][i_dia]
                contador += 1
            promedio = suma / contador
            resultados[(nombre_ciudad, i_semana+1)] = promedio
    return resultados

def imprimir(promedios):
    print("PROMEDIOS SEMANALES POR CIUDAD\n" + "-"*34)
    for (ciudad, semana), promedio in sorted(promedios.items()):
        print(f"{ciudad} - Semana {semana}: {promedio:.1f} °C")

if __name__ == "__main__":
    promedios = calcular_promedios(temperaturas, ciudades, semanas)
    imprimir(promedios)
