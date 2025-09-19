"""
Nombre del estudiante: Sharick Eliana Velandia Carvajal
Id: 1054253199
Grupo: 2130222A_2034
Programa: Ingenieria de Sistemas
Código Fuente: Autoría propia
"""

# ===============================
# Bloque 1: Entrada de datos
# Aquí solicitamos al usuario la información necesaria:
# - Precio inicial por kilo de papa
# - Tipo de papa (Pastusa o Sabanera)
# - Tamaño de la papa (1 o 2)
# ===============================
precio_inicial = float(input("Ingrese el precio inicial por kilo de papa: "))
tipo = input("Ingrese el tipo de papa (Pastusa / Sabanera): ").strip().capitalize()
tamano = int(input("Ingrese el tamaño de la papa (1 o 2): "))

# ===============================
# Bloque 2: Inicialización de variables
# Declaramos las variables de recargo y descuento en 0
# Estas se actualizarán según las condiciones
# ===============================
recargo = 0
descuento = 0

# ===============================
# Bloque 3: Proceso de decisión
# Usamos condicionales para aplicar el recargo o descuento
# dependiendo del tipo y tamaño de papa
# ===============================
if tipo == "Pastusa":
    if tamano == 1:
        recargo = 2000
    else:  # tamaño 2
        recargo = 3000
else:  # tipo Sabanera
    if tamano == 1:
        descuento = 4000
    else:  # tamaño 2
        descuento = 5000

# ===============================
# Bloque 4: Cálculo del precio final
# Aplicamos la fórmula:
# precio_final = precio_inicial + recargo - descuento
# ===============================
precio_final = precio_inicial + recargo - descuento

# ===============================
# Bloque 5: Salida de resultados
# Mostramos en pantalla la ganancia obtenida por el productor
# ===============================
print("La ganancia obtenida por el productor es:", precio_final)
