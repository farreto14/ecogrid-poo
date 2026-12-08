import random
from generadores import PanelSolar, Aerogenerador, MicroTurbinaHidro
from gestor_json import gestor
from base_datos import GestorBD

if __name__ == "__main__":
    gen = gestor()
    gen.leer_json()
    bd = GestorBD()

    climas = {1: "Soleado", 2: "Nublado", 3: "Lluvioso", 4: "Ventoso"}
    prioridades = ("Alta", "Media", "Baja")
    ultima_gen = None

    while True:
        print("\n=== ECOGRID-UCAB ===")
        print("1. Ver generadores | 2. Agregar | 3. Mantenimiento | 4. Simular jornada")
        print("5. Sectores (SQL)  | 6. Balance | 7. Guardar y salir")
        op = input("Opción: ").strip()

        try:
            if op == "1":
                equipos = gen.get_list()
                if not equipos:
                    print("No hay generadores registrados.")
                else:
                    for eq in equipos:
                        eq.mostrar_telemetria()
                        print("-" * 20)

            elif op == "2":
                tipo = input("1. Solar | 2. Eólico | 3. Hidro: ").strip()
                if tipo not in ("1", "2", "3"):
                    print("Tipo no válido.")
                    continue
                try:
                    cod = input("Código (ej. SOL-02): ").strip().upper()
                    cap = float(input("Capacidad (kWh): "))
                    salud = float(input("Salud (0-100): "))
                    if tipo == "1":
                        nuevo = PanelSolar(cod, cap, salud, float(input("Ángulo (0-90): ")))
                    elif tipo == "2":
                        nuevo = Aerogenerador(cod, cap, salud, float(input("Aspas (m): ")))
                    else:
                        nuevo = MicroTurbinaHidro(cod, cap, salud, float(input("Caudal (L/s): ")))
                    gen.agregar_generador(nuevo)
                except ValueError as e:
                    print(f"{e}")

            elif op == "3":
                eq = gen.filtrar_generador(input("Código del generador: ").strip().upper())
                if eq:
                    costo = eq.calcular_costo_mantenimiento()
                    m = input("Puntos a recuperar (Enter para preventivo +25%): ").strip()
                    if m == "":
                        eq.realizar_mantenimiento()
                    else:
                        eq.realizar_mantenimiento(float(m))
                    print(f"Costo: ${costo:.2f} | Salud: {eq.get_salud():.1f}%")

            elif op == "4":
                equipos = gen.get_list()
                if equipos:
                    clima = int(input("Clima (1.Soleado 2.Nublado 3.Lluvioso 4.Ventoso 5.Aleatorio): "))
                    if clima == 5:
                        clima = random.randint(1, 4)
                    if clima in climas:
                        print(f"\n--- Clima: {climas[clima]} ---")
                        total = 0.0
                        for eq in equipos:
                            kwh = eq.generar_energia(clima)
                            total += kwh
                        ultima_gen = total
                        print(f"Total generado: {total:.2f} kWh")
                    else:
                        print("clima no valido")
                else:
                    print(f"no hay equipos guardados")

            elif op == "5":
                while True:
                    print("\n--- Sectores ---")
                    print("1. Agregar | 2. Ver | 3. Actualizar | 4. Eliminar | 5. Volver")
                    sub = input("Opción: ").strip()
                    try:
                        if sub == "1":
                            nom = input("Nombre: ").strip()
                            dem = float(input("Demanda (kWh): "))
                            prio = input("Prioridad (Alta/Media/Baja): ").strip().capitalize()
                            bd.create(nom, dem, prio)

                        elif sub == "2":
                            f = input("Prioridad (Enter para todos): ").strip().capitalize()
                            if f != "" and f not in prioridades:
                                print("Prioridad no válida.")
                            else:
                                lista = bd.read(f)
                                if not lista:
                                    print("No hay sectores registrados.")
                                else:
                                    for s in lista:
                                        print(f"ID {s['id']} | {s['nombre']} | {s['demanda_kwh']} kWh | {s['prioridad']}")
                                        print(f"[OK] Datos leidos correctamente")

                        elif sub == "3":
                            id_s = int(input("ID: "))
                            d = input("Nueva demanda (Enter = igual): ").strip()
                            p = input("Nueva prioridad (Enter = igual): ").strip().capitalize()
                            if p and p not in prioridades:
                                print("Prioridad no válida.")
                            else:
                                bd.update(id_s, d, p)


                        elif sub == "4":
                            bd.delete(int(input("ID a eliminar: ")))

                        elif sub == "5":
                            break
                        else:
                            print("Opción no válida.")
                    except ValueError:
                        print("Ingresa un número válido.")

            elif op == "6":
                demanda = bd.obtener_demanda_total()
                if ultima_gen is None:
                    clima = int(input("Sin simulación previa. Clima (1.Soleado 2.Nublado 3.Lluvioso 4.Ventoso): "))
                    if clima not in climas:
                        print("Clima no válido.")
                        continue
                    generacion = 0.0
                    for eq in gen.get_list():
                        generacion += eq.generar_energia(clima, False)
                else:
                    generacion = ultima_gen
                bal = generacion - demanda
                print(f"\nGenerado: {generacion:.2f} kWh | Demanda: {demanda:.2f} kWh | Balance: {bal:+.2f} kWh")
                if bal > 0:
                    print("Estado: Superávit.")
                elif bal == 0:
                    print("Estado: Equilibrio.")
                else:
                    print("Estado: Déficit (revisar mantenimiento o desconectar prioridad Baja).")

            elif op == "7":
                gen.escribir_json()
                print("Datos guardados. Saliendo...")
                break
            else:
                print("Elige una opción del 1 al 7.")

        except ValueError:
            print("Ingresa un número válido.")