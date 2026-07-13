# 1. Datos iniciales del sistema (Diccionarios base)

# Diccionario 'planes': clave=codigo_plan, valor=[nombre_plan, tipo, duracion_meses, acceso_piscina, incluye_clases, horario]

planes = {
  'F001': ['Plan Básico', 'mensual', 1, False, False, 'libre'],
  'F002': ['Plan Full', 'mensual', 1, True, True, 'libre'],
  'F003': ['Plan Estudiante', 'trimestral', 3, False, True, 'tarde'],
  'F004': ['Plan Senior', 'trimestral', 3, True, False, 'mañana'],
  'F005': ['Plan Anual Pro', 'anual', 12, True, True, 'libre'],
  'F006': ['Plan Nocturno', 'mensual', 1, False, True, 'noche']
}

inscripciones = {
  'F001': [14990, 20],
  'F002': [22990, 10],
  'F003': [29990, 0],
  'F004': [35990, 6],
  'F005': [159990, 2],
  'F006': [18990, 15]
}

def validar_codigo(codigo):

  if not codigo or codigo.strip() == "":
    return False
  if codigo in planes or codigo in inscripciones:
    return False
  return True

def validar_nombre(nombre):
  if not nombre or nombre.strip() == "":
    return False
  return True

def validar_tipo(tipo):
  return tipo in ['mensual', 'trimestral', 'anual']

def validar_duracion(duracion_str):
  try:
    duracion = int(duracion_str)
    return duracion > 0
  except ValueError:
    return False

def validar_acceso_piscina(valor_str):
  return valor_str.lower() in ['s', 'n']

def validar_incluye_clases(valor_str):
  return valor_str.lower() in ['s', 'n']

def validar_horario(horario):
  if not horario or horario.strip() == "":
    return False
  return True

def validar_precio(precio_str):
  try:
    precio = int(precio_str)
    return precio > 0
  except ValueError:
    return False

def validar_cupos(cupos_str):
  try:
    cupos = int(cupos_str)
    return cupos >= 0
  except ValueError:
    return False

def leer_opcion():
  try:
    entrada = input("Seleccione una opción (1-6): ")
    opcion = int(entrada)
    if 1 <= opcion <= 6:

      return opcion
    else:

      print("Debe seleccionar una opción válida")

      return None
  except ValueError:
    print("Debe seleccionar una opción válida")
    return None

def cupos_tipo(tipo):
  tipo_buscado = tipo.lower()
  total_cupos = 0
  encontrado = False

  print(f"\n--- Buscando planes de tipo: {tipo} ---")
  for codigo, datos in planes.items():

    if datos[1].lower() == tipo_buscado:
      encontrado = True
      cupos_disponibles = inscripciones[codigo][1]
      total_cupos += cupos_disponibles
      print(f"Plan: {datos[0]} ({codigo}) | Cupos Disponibles: {cupos_disponibles}")

  if encontrado:
    print(f"Total cupos acumulados para tipo '{tipo}': {total_cupos}")
  else:
    print(f"No se encontraron planes del tipo '{tipo}'. Total cupos acumulados: 0")

def busqueda_precio(p_min, p_max):
  if p_min < 0 or p_max < 0 or p_min > p_max:
    print("Error en el rango de precios proporcionado.")
    return

  planes_filtrados = []
  for codigo, datos_insc in inscripciones.items():
    precio = datos_insc[0]
    cupos = datos_insc[1]

    if p_min <= precio <= p_max and cupos > 0:
      nombre_plan = planes[codigo][0]
      planes_filtrados.append(f"{nombre_plan}--{codigo}")

  if len(planes_filtrados) > 0:
    planes_filtrados.sort()
    print("\n--- Planes encontrados (disponibles y en rango) ---")
    for item in planes_filtrados:

      print(item)
  else:
    print("No hay planes en ese rango de precios.")

def buscar_codigo(codigo):
  return codigo.upper() in [c.upper() for c in inscripciones.keys()]

def actualizar_precio(codigo, nuevo_precio):
  codigo_normalizado = None
  for c in inscripciones.keys():
    if c.upper() == codigo.upper():
      codigo_normalizado = c
      break

  if codigo_normalizado and buscar_codigo(codigo_normalizado):
    inscripciones[codigo_normalizado][0] = nuevo_precio
    return True
  return False

def agregar_plan(codigo, nombre, tipo, duracion, acceso_piscina, incluye_clases, horario, precio, cupos):
  
  piscina_bool = True if acceso_piscina.lower() == 's' else False
  clases_bool = True if incluye_clases.lower() == 's' else False

  planes[codigo] = [nombre, tipo, int(duracion), piscina_bool, clases_bool, horario]
  inscripciones[codigo] = [int(precio), int(cupos)]
  return True

def eliminar_plan(codigo):

  codigo_normalizado = None
  for c in planes.keys():
    if c.upper() == codigo.upper():
      codigo_normalizado = c
      break
  if codigo_normalizado:
    del planes[codigo_normalizado]
    del inscripciones[codigo_normalizado]
    return True
  return False

def programa_principal():

  while True:
    print("\n==================== MENÚ PRINCIPAL ====================")
    print("1. Cupos por tipo de plan")
    print("2. Búsqueda de planes por rango de precio")
    print("3. Actualizar precio de plan")
    print("4. Agregar plan")
    print("5. Eliminar plan")
    print("6. Salir")
    print("========================================================")

    opcion = leer_opcion()
    if opcion is None:
      continue
    if opcion == 1:
      tipo = input("Ingrese el tipo de plan (mensual, trimestral, anual): ")
      cupos_tipo(tipo)
    elif opcion == 2:
      while True:
        try:

          p_min_str = input("Ingrese precio mínimo: ")
          p_max_str = input("Ingrese precio máximo: ")
          p_min = int(p_min_str)
          p_max = int(p_max_str)
          break
        except ValueError:
          print("Debe ingresar valores enteros")
          print("Debe ingresar valores enteros\n") 
      busqueda_precio(p_min, p_max)

    elif opcion == 3:
      while True:
        codigo = input("Ingrese el código del plan a actualizar: ")
        while True:
          precio_str = input("Ingrese el nuevo precio mensual: ")
          try:
            nuevo_precio = int(precio_str)
            if nuevo_precio > 0:
              break
            else:
              print("El precio debe ser un número entero mayor que cero.")
          except ValueError:
            print("El precio debe ser un número entero válido.")
        exito = actualizar_precio(codigo, nuevo_precio)
        if exito:
          print("Precio actualizado")
        else:
          print("El código no existe")
        resp = input("¿Desea actualizar otro precio (s/n)?: ")
        if resp.lower() != 's':
          break

    elif opcion == 4:
      print("\n--- Formulario para Registrar Nuevo Plan ---")
      codigo = input("Ingrese código del plan: ")
      if not validar_codigo(codigo):
        print("Error: Código vacío, con espacios o ya existente.")
        continue

      nombre = input("Ingrese nombre del plan: ")
      if not validar_nombre(nombre):
        print("Error: Nombre no válido.")
        continue

      tipo = input("Ingrese tipo de plan (mensual, trimestral, anual): ")
      if not validar_tipo(tipo):
        print("Error: Tipo incorrecto. Debe ser 'mensual', 'trimestral' o 'anual'.")
        continue

      duracion = input("Ingrese duración (meses): ")
      if not validar_duracion(duracion):
        print("Error: Duración inválida.")
        continue
      
      piscina = input("¿Incluye acceso a piscina? (s/n): ")
      if not validar_acceso_piscina(piscina):
        print("Error: Respuesta inválida.")
        continue

      clases = input("¿Incluye clases grupales? (s/n): ")
      if not validar_incluye_clases(clases):
        print("Error: Respuesta inválida.")
        continue

      horario = input("Ingrese franja horaria: ")
      if not validar_horario(horario):
        print("Error: Horario vacío.")
        continue

      precio = input("Ingrese precio mensual ($): ")
      if not validar_precio(precio):
        print("Error: Precio inválido o menor a cero.")
        continue

      cupos = input("Ingrese cantidad de cupos: ")
      if not validar_cupos(cupos):
        print("Error: Cupos inválidos o negativos.")
        continue

      agregar_plan(codigo, nombre, tipo, duracion, piscina, clases, horario, precio, cupos)
      print("Plan registrado con éxito en ambos diccionarios de datos.")

    elif opcion == 5:
      codigo = input("Ingrese el código del plan que desea eliminar: ")
      if eliminar_plan(codigo):
        print("Plan eliminado correctamente de los registros.")
      else:
        print("Error: El código ingresado no corresponde a ningún plan.")

    elif opcion == 6:
      print("¡Gracias por utilizar el sistema FitPass! Saliendo...")
      break

if __name__ == '__main__':

  programa_principal()