import random
import string
import sys
import datetime


COLEGIO_NOMBRE = "ADSO.COM"
MAX_INTENTOS_LOGIN = 3
NOTA_MIN_APROBACION = 3.0

ASIGNATURAS = ["matemáticas", "español", "ciencias", "historia", "inglés", "arte", "educación física"]


# Coordinadores
coord_nombres = []
coord_documentos = []
coord_correos = []
coord_usuarios = []
coord_contras = []
coord_bloqueados = []  # 0 activo, 1 bloqueado
coord_intentos = []

# Profesores
prof_nombres = []
prof_documentos = []
prof_correos = []
prof_usuarios = []
prof_contras = []
prof_bloqueados = []
prof_intentos = []
prof_cursos = []
prof_materia_idx = []

# Estudiantes
estu_nombres = []
estu_documentos = []
estu_correos = []
estu_usuarios = []
estu_contras = []
estu_bloqueados = []
estu_intentos = []
estu_cursos = []

# Materias (permite registrar materias nuevas)
materias_nombres = list(ASIGNATURAS)  # inicialmente las asignaturas por defecto

# Notas
notas_doc = []
notas_materia_idx = []
notas_valores = []  # valor numérico (0-5 o según escala)

# Asistencia
asis_doc = []
asis_fecha = []
asis_estado = []  # "P" = presente, "A" = ausente

# Reportes / Logs
logs = []

# Datos demo base (opcional)
coord_nombres.append("coordinador principal")
coord_documentos.append("11111111")
coord_usuarios.append("cocoordinador")
coord_contras.append("Coord*123")
coord_bloqueados.append(0)
coord_intentos.append(0)


prof_nombres.append("DEIVIS DAVID JIMENEZ")
prof_documentos.append("12345678")
prof_usuarios.append("ddjimenez")
prof_contras.append("Profe*7890")
prof_bloqueados.append(0)
prof_intentos.append(0)
prof_cursos.append(6)
prof_materia_idx.append(0)

estu_nombres.append("ANA MARIA PEREZ")
estu_documentos.append("87654321")
estu_usuarios.append("anperez")
estu_contras.append("Estud*1234")
estu_bloqueados.append(0)
estu_intentos.append(0)
estu_cursos.append(6)


while True:
    print("\n=====================================================")
    print(f"      SISTEMA ACADÉMICO - {COLEGIO_NOMBRE} ")
    print("=====================================================")
    print("1 - Registrar")
    print("2 - iniciar sesion: (coordinador / profesor / estudiante)")
    print("3 - Gestión de materias")
    print("4 - Reportes y consultas")
    print("6 - Salir")
    opcion_principal = input("Seleccione opción: ").strip()
    

    # -----------------------
    # SALIR
    # -----------------------
    if opcion_principal == "6":
        print("Saliendo del sistema. ¡Hasta luego!")
        exit("")

    # -----------------------
    # GESTIÓN DE USUARIOS
    # -----------------------
    if opcion_principal == "1":
        while True:
            print("\n--- GESTIÓN DE USUARIOS ---")
            print("A - Registrar profesor")
            print("B - Registrar estudiante")
            print("C - Volver al menú principal")
            opt_u = input("Seleccione: ").strip().upper()

            # VOLVER
            if opt_u == "C":
                break


            # -----------------------
            # REGISTRAR COORDINADOR
            # -----------------------
            if opt_u == "A":
                print("\n>>> Registro de Profesor")
                nom = input("Nombres completos: ").strip().upper()
                while True:
                    doc = input("Documento: ").strip()
                    if doc.isdigit() and len(doc)>=7 and len(doc)<=10:
                        doc = int(doc)
                        break
                    else:
                        print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                        print("")

                if doc in prof_documentos or doc in estu_documentos or doc in coord_documentos:
                    print("Error: documento ya registrado.")
                    continue

                try:
                    curso = int(input("Curso que dictará (6-11): ").strip())
                    if curso < 6 or curso > 11:
                        print("Curso inválido.")
                        continue
                except:
                    print("Curso inválido.")
                    continue

                print("Materias disponibles:")
                for idx in range(len(materias_nombres)):
                    print(idx, "-", materias_nombres[idx])
                try:
                    idx_mat = int(input("Seleccione índice de materia: ").strip())
                    if idx_mat < 0 or idx_mat >= len(materias_nombres):
                        print("Materia inválida.")
                        continue
                except:
                    print("Materia inválida.")
                    continue

                partes = nom.split()
                inicial1 = partes[0][0].lower()
                inicial2 = partes[1][0].lower() if len(partes) > 1 else "x"
                apellido = partes[-1].lower()
                usuario_gen = inicial1 + inicial2 + apellido

                # contraseña
                MAY = string.ascii_uppercase
                MIN = string.ascii_lowercase
                NUM = string.digits
                S = "!@#$%&*?"
                contra_gen = random.choice(MAY) + random.choice(MIN) + random.choice(NUM) + random.choice(S)
                while len(contra_gen) < 8:
                    contra_gen += random.choice(MAY + MIN + NUM)

                prof_nombres.append(nom)
                prof_documentos.append(doc)
                prof_usuarios.append(usuario_gen)
                prof_contras.append(contra_gen)
                prof_bloqueados.append(0)
                prof_intentos.append(0)
                prof_cursos.append(curso)
                prof_materia_idx.append(idx_mat)

                logs.append(f"{datetime.datetime.now()}: Profesor registrado {doc}")
                print("Profesor registrado correctamente.")
                print("Usuario:", usuario_gen)
                print("Contraseña:", contra_gen)
                continue


            # -----------------------
            # REGISTRAR ESTUDIANTE
            # -----------------------
            if opt_u == "B":
                print("\n>>> Registro de Estudiante")
                nom = input("Nombres completos: ").strip().upper()
                while True:
                    doc = input("Documento: ").strip()
                    if doc.isdigit() and len(doc)>=7 and len(doc)<=10:
                        doc = int(doc)
                        break
                    else:
                        print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                        print("")

                if doc in estu_documentos or doc in prof_documentos or doc in coord_documentos:
                    print("Error: documento ya registrado.")
                    continue

                try:
                    curso = int(input("Curso del estudiante (6-11): ").strip())
                    if curso < 6 or curso > 11:
                        print("Curso inválido.")
                        continue
                except:
                    print("Curso inválido.")
                    continue


                partes = nom.split()
                inicial1 = partes[0][0].lower()
                inicial2 = partes[1][0].lower() if len(partes) > 1 else "x"
                apellido = partes[-1].lower()
                usuario_gen = inicial1 + inicial2 + apellido

                # contraseña
                MAY = string.ascii_uppercase
                MIN = string.ascii_lowercase
                NUM = string.digits
                S = "!@#$%&*?"
                contra_gen = random.choice(MAY) + random.choice(MIN) + random.choice(NUM) + random.choice(S)
                while len(contra_gen) < 8:
                    contra_gen += random.choice(MAY + MIN + NUM)

                estu_nombres.append(nom)
                estu_documentos.append(doc)
                estu_usuarios.append(usuario_gen)
                estu_contras.append(contra_gen)
                estu_bloqueados.append(0)
                estu_intentos.append(0)
                estu_cursos.append(curso)

                logs.append(f"{datetime.datetime.now()}: Estudiante registrado {doc}")
                print("Estudiante registrado.")
                print("Usuario:", usuario_gen)
                print("Contraseña:", contra_gen)
                continue



    # -----------------------
    # LOGIN Y MENUS INTERNOS
    # -----------------------
    if opcion_principal == "2":
        print("\n--- MENÚ ---")
        rol_user = ""
        usuario_in = input("Usuario: ").strip().lower()
        contrasena_in = input("Contraseña: ").strip()

        # intente coordinadores
        encontrado = False
        pos_u = -1
        i = 0
        while i < len(coord_usuarios):
            if usuario_in == coord_usuarios[i]:
                pos_u = i
                encontrado = True
                break
            i += 1

        if encontrado:
            if coord_bloqueados[pos_u] == 1:
                print("Cuenta coordinador bloqueada. Contacte al administrador.")
                continue
            if coord_contras[pos_u] == contrasena_in:
                rol_user = "coordinador"
                coord_intentos[pos_u] = 0
                print("Login exitoso como COORDINADOR.")
            else:
                coord_intentos[pos_u] += 1
                print("Contraseña incorrecta.")
                if coord_intentos[pos_u] >= MAX_INTENTOS_LOGIN:
                    coord_bloqueados[pos_u] = 1
                    print("Coordinador bloqueado por demasiados intentos.")
                continue

        else:
            # revisar profesores
            encontrado = False
            j = 0
            while j < len(prof_usuarios):
                if usuario_in == prof_usuarios[j]:
                    pos_u = j
                    encontrado = True
                    break
                j += 1

            if encontrado:
                if prof_bloqueados[pos_u] == 1:
                    print("Cuenta profesor bloqueada.")
                    continue
                if prof_contras[pos_u] == contrasena_in:
                    rol_user = "profesor"
                    prof_intentos[pos_u] = 0
                    print("Login exitoso como PROFESOR.")
                else:
                    prof_intentos[pos_u] += 1
                    print("Contraseña incorrecta.")
                    if prof_intentos[pos_u] >= MAX_INTENTOS_LOGIN:
                        prof_bloqueados[pos_u] = 1
                        print("Profesor bloqueado por intentos fallidos.")
                    continue
            else:
                # revisar estudiantes
                encontrado = False
                k = 0
                while k < len(estu_usuarios):
                    if usuario_in == estu_usuarios[k]:
                        pos_u = k
                        encontrado = True
                        break
                    k += 1

                if encontrado:
                    if estu_bloqueados[pos_u] == 1:
                        print("Cuenta estudiante bloqueada.")
                        continue
                    if estu_contras[pos_u] == contrasena_in:
                        rol_user = "estudiante"
                        estu_intentos[pos_u] = 0
                        print("Login exitoso como ESTUDIANTE.")
                    else:
                        estu_intentos[pos_u] += 1
                        print("Contraseña incorrecta.")
                        if estu_intentos[pos_u] >= MAX_INTENTOS_LOGIN:
                            estu_bloqueados[pos_u] = 1
                            print("Estudiante bloqueado por intentos fallidos.")
                        continue
                else:
                    print("Usuario no encontrado.")
                    continue

        # -----------------------
        # MENU COORDINADOR
        # -----------------------
        if rol_user == "coordinador":
            while True:
                print("\n--- MENÚ COORDINADOR ---")
                print("1. Mostrar todos los usuarios")
                print("2. Crear materia nueva")
                print("3. Ver registros  del sistema")
                print("4. Generar reporte general de notas por materia")
                print("5 - Modificar usuario")
                print("6 - Eliminar usuario")
                print("7 - Cambiar contraseña usuario")
                print("8. Volver")
                op_c = input("Seleccione opción: ").strip()

                if op_c == "8":
                    break

                if op_c == "1":
                    print("\n>> Coordinadores:")
                    for i in range(len(coord_nombres)):
                        estado = "BLOQUEADO" if coord_bloqueados[i] == 1 else "ACTIVO"
                        print(i+1, coord_nombres[i], "-", coord_documentos[i], "-", coord_usuarios[i], "-", estado)
                    print("\n>> Profesores:")
                    for i in range(len(prof_nombres)):
                        estado = "BLOQUEADO" if prof_bloqueados[i] == 1 else "ACTIVO"
                        mat = materias_nombres[prof_materia_idx[i]] if i < len(prof_materia_idx) else "N/A"
                        print(i+1, prof_nombres[i], "-", prof_documentos[i], "-", prof_usuarios[i], "-", "Curso:"+str(prof_cursos[i]), "-", mat, "-", estado)
                    print("\n>> Estudiantes:")
                    for i in range(len(estu_nombres)):
                        estado = "BLOQUEADO" if estu_bloqueados[i] == 1 else "ACTIVO"
                        print(i+1, estu_nombres[i], "-", estu_documentos[i], "-", estu_usuarios[i], "-", "Curso:"+str(estu_cursos[i]), "-", estado)
                    continue

                if op_c == "2":
                    print("\n>>> Crear nueva materia")
                    nueva = input("Nombre materia: ").strip().lower()
                    if nueva == "":
                        print("Nombre inválido.")
                        continue
                    materias_nombres.append(nueva)
                    logs.append(f"{datetime.datetime.now()}: Materia creada {nueva}")
                    print("Materia añadida:", nueva)
                    continue

                if op_c == "3":
                    print("\n--- REGISTROS DEL SISTEMA ---")
                    if len(logs) == 0:
                        print("No hay registros.")
                    else:
                        for l in logs:
                            print(l)
                    continue

                if op_c == "4":
                    print("\n>>> Reporte general de notas por materia")
                    if len(notas_doc) == 0:
                        print("No hay notas registradas.")
                        continue
                    # calcular promedio por materia
                    for m in range(len(materias_nombres)):
                        suma = 0.0
                        cuenta = 0
                        for t in range(len(notas_doc)):
                            if notas_materia_idx[t] == m:
                                suma += notas_valores[t]
                                cuenta += 1
                        if cuenta > 0:
                            prom = suma / cuenta
                            print(f"Materia {m} - {materias_nombres[m]} -> Promedio: {round(prom,2)} ({cuenta} notas)")
                        else:
                            print(f"Materia {m} - {materias_nombres[m]} -> Sin notas")
                    continue

                
                if op_c == "5":
                    print("\n>>> Modificar usuario (coordinador/profesor/estudiante)")
                    doc_bus = input("Ingrese documento del usuario a modificar: ").strip()

                    # buscar en coordinadores
                    if doc_bus in coord_documentos:
                        pos = coord_documentos.index(doc_bus)
                        print("Coordinador encontrado:", coord_nombres[pos])
                        nuevo_nom = input("Nuevo nombre (enter para no cambiar): ").strip().lower()
                        nuevo_correo = input("Nuevo correo (enter para no cambiar): ").strip().lower()
                        if nuevo_nom != "":
                            coord_nombres[pos] = nuevo_nom
                        logs.append(f"{datetime.datetime.now()}: Coordinador modificado {doc_bus}")
                        print("Datos actualizados.")
                        continue

                    # buscar en profesores
                    if doc_bus in prof_documentos:
                        pos = prof_documentos.index(doc_bus)
                        print("Profesor encontrado:", prof_nombres[pos])
                        nuevo_nom = input("Nuevo nombre (enter para no cambiar): ").strip().upper()
                        nuevo_curso = input("Nuevo curso (enter para no cambiar): ").strip()
                        print("Materias actuales:", materias_nombres[prof_materia_idx[pos]])
                        print("Si desea cambiar materia, indique índice (enter para no cambiar):")
                        for i in range(len(materias_nombres)):
                            print(i, "-", materias_nombres[i])
                        nuevo_idx = input("Índice nueva materia: ").strip()
                        if nuevo_nom != "":
                            prof_nombres[pos] = nuevo_nom
                        if nuevo_correo != "":
                            prof_correos[pos] = nuevo_correo
                        if nuevo_curso != "":
                            try:
                                nc = int(nuevo_curso)
                                prof_cursos[pos] = nc
                            except:
                                pass
                        if nuevo_idx != "":
                            try:
                                ni = int(nuevo_idx)
                                if 0 <= ni < len(materias_nombres):
                                    prof_materia_idx[pos] = ni
                            except:
                                pass
                        logs.append(f"{datetime.datetime.now()}: Profesor modificado {doc_bus}")
                        print("Profesor actualizado.")
                        continue

                    # buscar en estudiantes
                    if doc_bus in estu_documentos:
                        pos = estu_documentos.index(doc_bus)
                        print("Estudiante encontrado:", estu_nombres[pos])
                        nuevo_nom = input("Nuevo nombre (enter para no cambiar): ").strip().upper()
                        nuevo_curso = input("Nuevo curso (enter para no cambiar): ").strip()
                        if nuevo_nom != "":
                            estu_nombres[pos] = nuevo_nom
                        if nuevo_curso != "":
                            try:
                                nc = int(nuevo_curso)
                                estu_cursos[pos] = nc
                            except:
                                pass
                        logs.append(f"{datetime.datetime.now()}: Estudiante modificado {doc_bus}")
                        print("Estudiante actualizado.")
                        continue

                    print("Documento no encontrado en el sistema.")
                    continue

                
                if op_c == "6":
                    print("\n>>> Eliminar usuario")
                    while True:
                        doc_elim = input("Documento usuario a eliminar: ").strip()
                        if doc_elim.isdigit() and len(doc_elim)>=7 and len(doc_elim)<=10:
                            doc_elim = int(doc_elim)
                            break
                        else:
                            print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                            print("")

                    if doc_elim in coord_documentos:
                        pos = coord_documentos.index(doc_elim)
                        coord_nombres.pop(pos)
                        coord_documentos.pop(pos)
                        coord_usuarios.pop(pos)
                        coord_contras.pop(pos)
                        coord_bloqueados.pop(pos)
                        coord_intentos.pop(pos)
                        logs.append(f"{datetime.datetime.now()}: Coordinador eliminado {doc_elim}")
                        print("Coordinador eliminado.")
                        continue

                    if doc_elim in prof_documentos:
                        pos = prof_documentos.index(doc_elim)
                        prof_nombres.pop(pos)
                        prof_documentos.pop(pos)
                        prof_usuarios.pop(pos)
                        prof_contras.pop(pos)
                        prof_bloqueados.pop(pos)
                        prof_intentos.pop(pos)
                        prof_cursos.pop(pos)
                        prof_materia_idx.pop(pos)
                        logs.append(f"{datetime.datetime.now()}: Profesor eliminado {doc_elim}")
                        print("Profesor eliminado.")
                        continue

                    if doc_elim in estu_documentos:
                        pos = estu_documentos.index(doc_elim)
                        estu_nombres.pop(pos)
                        estu_documentos.pop(pos)
                        estu_usuarios.pop(pos)
                        estu_contras.pop(pos)
                        estu_bloqueados.pop(pos)
                        estu_intentos.pop(pos)
                        estu_cursos.pop(pos)
                        logs.append(f"{datetime.datetime.now()}: Estudiante eliminado {doc_elim}")
                        print("Estudiante eliminado.")
                        continue

                    print("Documento no encontrado.")
                    continue

                
                if op_c == "7":
                    print("\n>>> Cambiar contraseña")
                    while True:
                        doc_cam = input("Documento usuario: ").strip()
                        if doc_cam.isdigit() and len(doc_cam)>=7 and len(doc_cam)<=10:
                            doc_cam= int(doc_cam)
                            break
                        else:
                            print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                            print("")
                    nuevo_pass = input("Nueva contraseña (mín 6 caracteres): ").strip()
                    if len(nuevo_pass) < 6:
                        print("Contraseña demasiado corta.")
                        continue

                    if doc_cam in coord_documentos:
                        pos = coord_documentos.index(doc_cam)
                        coord_contras[pos] = nuevo_pass
                        logs.append(f"{datetime.datetime.now()}: Contraseña coordinador cambiada {doc_cam}")
                        print("Contraseña actualizada.")
                        continue

                    if doc_cam in prof_documentos:
                        pos = prof_documentos.index(doc_cam)
                        prof_contras[pos] = nuevo_pass
                        logs.append(f"{datetime.datetime.now()}: Contraseña profesor cambiada {doc_cam}")
                        print("Contraseña actualizada.")
                        continue

                    if doc_cam in estu_documentos:
                        pos = estu_documentos.index(doc_cam)
                        estu_contras[pos] = nuevo_pass
                        logs.append(f"{datetime.datetime.now()}: Contraseña estudiante cambiada {doc_cam}")
                        print("Contraseña actualizada.")
                        continue

                    print("Documento no encontrado.")
                    continue

               
                    

        # -----------------------
        # MENU PROFESOR
        # -----------------------
        if rol_user == "profesor":
            # pos_u corresponde al indice del profesor que hizo login
            while True:
                print("\n--- MENÚ PROFESOR ---")
                print("1. Registrar notas de un estudiante")
                print("2. Mostrar notas por materia")
                print("3. Registrar asistencia")
                print("4. Consultar asistencia estudiante")
                print("5. Volver")
                op_p = input("Seleccione: ").strip()

                if op_p == "5":
                    break

                if op_p == "1":
                    print("\n>>> Registrar notas")
                    while True:
                        doc_est = input("Documento del estudiante: ").strip()
                        if doc_est.isdigit() and len(doc_est)>=7 and len(doc_est)<=10:
                            doc_est = int(doc_est)
                            break
                        else:
                            print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                            print("")
                    if doc_est not in estu_documentos:
                        print("Estudiante no encontrado.")
                        continue
                    pos_est = estu_documentos.index(doc_est)
                    print("Materias disponibles:")
                    for idx in range(len(materias_nombres)):
                        print(idx, "-", materias_nombres[idx])
                    try:
                        idx_mat = int(input("Ingrese índice de materia: ").strip())
                        if idx_mat < 0 or idx_mat >= len(materias_nombres):
                            print("Índice inválido.")
                            continue
                    except:
                        print("Índice inválido.")
                        continue
                    valor = input("Ingrese nota (numérica): ").strip()
                    try:
                        v = float(valor)
                        notas_doc.append(doc_est)
                        notas_materia_idx.append(idx_mat)
                        notas_valores.append(v)
                        logs.append(f"{datetime.datetime.now()}: Nota registrada {doc_est} mat:{idx_mat} val:{v}")
                        print("Nota registrada.")
                    except:
                        print("Valor de nota inválido.")
                    continue

                if op_p == "2":
                    print("\n>>> Mostrar notas por materia")
                    for i in range(len(materias_nombres)):
                        print("\nMateria", i, "-", materias_nombres[i])
                        hay = False
                        for j in range(len(notas_doc)):
                            if notas_materia_idx[j] == i:
                                print("Doc:", notas_doc[j], "- Nota:", notas_valores[j])
                                hay = True
                        if not hay:
                            print("Sin notas para esta materia.")
                    continue

                if op_p == "3":
                    print("\n>>> Registrar asistencia")
                    doc_a = input("Documento estudiante: ").strip()
                    if doc_a not in estu_documentos:
                        print("Estudiante no encontrado.")
                        continue
                    est = input("Estado (P = Presente / A = Ausente): ").strip().upper()
                    if est not in ["P", "A"]:
                        print("Estado inválido.")
                        continue
                    asis_doc.append(doc_a)
                    asis_estado.append(est)
                    logs.append(f"{datetime.datetime.now()}: Asistencia {doc_a} {est}")
                    print("Asistencia registrada.")
                    continue

                if op_p == "4":
                    print("\n>>> Consultar asistencia de un estudiante")
                    doc_q = input("Documento: ").strip()
                    while True:
                        doc_q = input("Documento: ").strip()
                        if doc_q.isdigit() and len(doc_q)>=7 and len(doc_q)<=10:
                            doc_q = int(doc_q )
                            break
                        else:
                            print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                            print("")
                    if doc_q not in estu_documentos:
                        print("No existe estudiante.")
                        continue
                    print("Asistencias registradas:")
                    found = False
                    for i in range(len(asis_doc)):
                        if asis_doc[i] == doc_q:
                            print(asis_fecha[i], "-", asis_estado[i])
                            found = True
                    if not found:
                        print("No hay registros de asistencia para este estudiante.")
                    continue

                print("Opción inválida profesor.")

        # -----------------------
        # MENU ESTUDIANTE
        # -----------------------
        if rol_user == "estudiante":
            while True:
                print("\n--- MENÚ ESTUDIANTE ---")
                print("1. Ver mis datos")
                print("2. Ver mis notas")
                print("3. Ver mi asistencia")
                print("4. Volver")
                op_e = input("Seleccione: ").strip()

                if op_e == "4":
                    break

                if op_e == "1":
                    print("\nMis datos:")
                    print("Nombre:", estu_nombres[pos_u])
                    print("Documento:", estu_documentos[pos_u])
                    print("Usuario:", estu_usuarios[pos_u])
                    continue

                if op_e == "2":
                    print("\nMis notas:")
                    tiene = False
                    for i in range(len(notas_doc)):
                        if notas_doc[i] == estu_documentos[pos_u]:
                            print("Materia:", materias_nombres[notas_materia_idx[i]], "- Nota:", notas_valores[i])
                            tiene = True
                    if not tiene:
                        print("No tiene notas registradas.")
                    else:
                        # promedio
                        suma = 0.0
                        cuenta = 0
                        for i in range(len(notas_doc)):
                            if notas_doc[i] == estu_documentos[pos_u]:
                                suma += notas_valores[i]
                                cuenta += 1
                        if cuenta > 0:
                            prom = suma / cuenta
                            estado = "APROBADO" if prom >= NOTA_MIN_APROBACION else "REPROBADO"
                            print("Promedio:", round(prom,2), "-", estado)
                    continue

                if op_e == "3":
                    print("\nMi historial de asistencia:")
                    found = False
                    for i in range(len(asis_doc)):
                        if asis_doc[i] == estu_documentos[pos_u]:
                            print(asis_fecha[i], "-", asis_estado[i])
                            found = True
                    if not found:
                        print("No hay registros de asistencia.")
                    continue

                print("Opción inválida estudiante.")

    # -----------------------
    # GESTIÓN DE MATERIAS (MENÚ GENERAL)
    # -----------------------
    if opcion_principal == "3":
        while True:
            print("\n--- GESTIÓN DE MATERIAS ---")
            print("1. Mostrar materias")
            print("2. Añadir materia")
            print("3. Eliminar materia (si no tiene notas asociadas)")
            print("4. Volver")
            op_m = input("Seleccione: ").strip()

            if op_m == "4":
                break

            if op_m == "1":
                print("\nMaterias registradas:")
                for i in range(len(materias_nombres)):
                    print(i, "-", materias_nombres[i])
                continue

            if op_m == "2":
                nueva = input("Nombre nueva materia: ").strip().lower()
                if nueva == "":
                    print("Nombre inválido.")
                    continue
                materias_nombres.append(nueva)
                logs.append(f"{datetime.datetime.now()}: Materia registrada {nueva}")
                print("Materia añadida.")
                continue

            if op_m == "3":
                try:
                    for del_idx in range(len(materias_nombres)):
                        print(del_idx, "-", materias_nombres[del_idx])
                    idx_d = int(input("Índice materia a eliminar: ").strip())
                    if idx_d < 0 or idx_d >= len(materias_nombres):
                        print("Índice inválido.")
                        continue
                    # comprobar si tiene notas
                    tiene_notas = False
                    for j in range(len(notas_materia_idx)):
                        if notas_materia_idx[j] == idx_d:
                            tiene_notas = True
                            break
                    if tiene_notas:
                        print("No se puede eliminar. Existen notas asociadas.")
                        continue
                    # actualizar índices en prof_materia_idx y en notas_materia_idx
                    materias_nombres.pop(idx_d)
                    # actualizar profesores
                    for p in range(len(prof_materia_idx)):
                        if prof_materia_idx[p] == idx_d:
                            prof_materia_idx[p] = 0  # asignar a materia 0 por defecto
                        elif prof_materia_idx[p] > idx_d:
                            prof_materia_idx[p] -= 1
                    # actualizar notas
                    for n in range(len(notas_materia_idx)):
                        if notas_materia_idx[n] > idx_d:
                            notas_materia_idx[n] -= 1
                    logs.append(f"{datetime.datetime.now()}: Materia eliminada idx {idx_d}")
                    print("Materia eliminada.")
                except:
                    print("Error al eliminar materia.")
                continue

            print("Opción inválida materias.")

    # -----------------------
    # REPORTES Y CONSULTAS
    # -----------------------
    if opcion_principal == "4":
        while True:
            print("\n--- REPORTES Y CONSULTAS ---")
            print("1. Reporte por estudiante (notas, promedio, asistencia)")
            print("2. Reporte por materia (promedio, cantidad de notas)")
            print("3. Estudiantes con promedio bajo")
            print("4. Volver")
            op_r = input("Seleccione: ").strip()

            if op_r == "4":
                break

            if op_r == "1":
                while True:
                    doc_r = input("Documento del estudiante: ").strip()
                    if doc_r.isdigit() and len(doc_r)>=7 and len(doc_r)<=10:
                        doc_r = int(doc_r)
                        break
                    else:
                        print("Solo debe ser número, y debe contener entre  (7-10) digitos")
                        print("")
                if doc_r not in estu_documentos:
                    print("No existe estudiante.")
                    continue
                # mostrar datos
                pos_r = estu_documentos.index(doc_r)
                print("\nDatos estudiante:")
                print("Nombre:", estu_nombres[pos_r])
                print("Notas:")
                suma = 0.0
                cuenta = 0
                for i in range(len(notas_doc)):
                    if notas_doc[i] == doc_r:
                        print("Materia:", materias_nombres[notas_materia_idx[i]], "- Nota:", notas_valores[i])
                        suma += notas_valores[i]
                        cuenta += 1
                if cuenta > 0:
                    prom = suma / cuenta
                    print("Promedio:", round(prom,2))
                else:
                    print("Sin notas registradas.")
                print("Asistencia:")
                for i in range(len(asis_doc)):
                    if asis_doc[i] == doc_r:
                        print(asis_fecha[i], "-", asis_estado[i])
                continue

            if op_r == "2":
                for m in range(len(materias_nombres)):
                    suma = 0.0
                    cuenta = 0
                    for i in range(len(notas_doc)):
                        if notas_materia_idx[i] == m:
                            suma += notas_valores[i]
                            cuenta += 1
                    if cuenta > 0:
                        print(f"Materia {m} - {materias_nombres[m]} -> Promedio: {round(suma/cuenta,2)} ({cuenta} notas)")
                    else:
                        print(f"Materia {m} - {materias_nombres[m]} -> Sin notas")
                continue

            if op_r == "3":
                umbral = input("Umbral de promedio (por defecto 3.0): ").strip()
                try:
                    if umbral == "":
                        th = 3.0
                    else:
                        th = float(umbral)
                except:
                    th = 3.0
                estudiantes_bajos = []
                for e in range(len(estu_documentos)):
                    suma = 0.0
                    cuenta = 0
                    for i in range(len(notas_doc)):
                        if notas_doc[i] == estu_documentos[e]:
                            suma += notas_valores[i]
                            cuenta += 1
                    if cuenta > 0:
                        prom = suma / cuenta
                        if prom < th:
                            estudiantes_bajos.append((estu_documentos[e], estu_nombres[e], round(prom,2)))
                if len(estudiantes_bajos) == 0:
                    print("No hay estudiantes por debajo del umbral.")
                else:
                    print("Estudiantes con promedio bajo:")
                    for t in estudiantes_bajos:
                        print(t[0], "-", t[1], "-", t[2])
                continue

            print("Opción inválida reportes.")


    print("Opción principal inválida. Intente nuevamente.")
