import csv
import json
from datetime import datetime
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
PARTICIPANTES_PATH = BASE_DIR / "config" / "participantes.json"
RESUMEN_PATH = BASE_DIR / "avances" / "resumen-acumulado.json"
HISTORIAL_PATH = BASE_DIR / "avances" / "historial-sesiones.csv"
SESIONES_DIR = BASE_DIR / "sesiones"


def cargar_json(ruta):
    with open(ruta, "r", encoding="utf-8-sig") as f:
        return json.load(f)


def guardar_json(ruta, datos):
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(datos, f, ensure_ascii=False, indent=2)


def obtener_explicacion_item(carpeta_sesion, numero_item, item_id):
    exp_path = carpeta_sesion / "explicaciones.md"
    if not exp_path.exists():
        return "Revisa la explicación correspondiente en explicaciones.md."

    texto = exp_path.read_text(encoding="utf-8")
    encabezado = f"## {numero_item}. {item_id}"
    idx = texto.find(encabezado)
    if idx == -1:
        return "Revisa la explicación correspondiente en explicaciones.md."

    siguiente = texto.find("\n## ", idx + len(encabezado))
    bloque = texto[idx:siguiente] if siguiente != -1 else texto[idx:]
    for linea in bloque.splitlines():
        if linea.startswith("- **Por qué es la "):
            return linea
    return bloque.strip()


def recalcular_sumatoria():
    config_p = cargar_json(PARTICIPANTES_PATH)
    participantes = config_p["participantes"]

    acumulado = {
        p["id"]: {"aciertos_acumulados": 0, "errores_acumulados": 0, "porcentaje_actual": 0.0}
        for p in participantes
    }
    total_preguntas_global = 0
    sesiones_carpetas = sorted([d for d in SESIONES_DIR.iterdir() if d.is_dir()])

    filas_csv = []
    for carpeta in sesiones_carpetas:
        if not (carpeta / "preguntas.json").exists() or not (carpeta / "resultados-participantes.json").exists():
            continue
        preg_data = cargar_json(carpeta / "preguntas.json")
        res_data = cargar_json(carpeta / "resultados-participantes.json")
        total_p = preg_data.get("total_preguntas", len(preg_data.get("preguntas", [])))
        total_preguntas_global += total_p

        for p in participantes:
            pid = p["id"]
            reg = res_data.get("registros", {}).get(pid, {"aciertos": 0, "errores": 0})
            aciertos = int(reg.get("aciertos", 0))
            errores = int(reg.get("errores", 0))

            acumulado[pid]["aciertos_acumulados"] += aciertos
            acumulado[pid]["errores_acumulados"] += errores

            pct_sesion = round((aciertos / total_p) * 100, 2) if total_p > 0 else 0.0
            filas_csv.append([
                carpeta.name,
                datetime.now().strftime("%Y-%m-%d"),
                pid,
                p["nombre"],
                aciertos,
                total_p,
                pct_sesion,
                acumulado[pid]["aciertos_acumulados"],
            ])

    for pid, datos in acumulado.items():
        if total_preguntas_global > 0:
            datos["porcentaje_actual"] = round(
                (datos["aciertos_acumulados"] / total_preguntas_global) * 100, 2
            )

    resumen_final = {
        "sesiones_iniciadas": len(sesiones_carpetas),
        "total_preguntas_aplicadas": total_preguntas_global,
        "por_participante": acumulado,
    }
    guardar_json(RESUMEN_PATH, resumen_final)

    with open(HISTORIAL_PATH, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow([
            "sesion",
            "fecha",
            "participante_id",
            "participante_nombre",
            "aciertos",
            "total_preguntas",
            "porcentaje_sesion",
            "acumulado_puntos",
        ])
        writer.writerows(filas_csv)


def ejecutar_sesion_interactiva():
    config_p = cargar_json(PARTICIPANTES_PATH)
    participantes = config_p["participantes"]

    print("\n=== REGISTRO INTERACTIVO DE SESIÓN ===")
    sesion_cod = input("Código de sesión (ej. sesion-01): ").strip().lower()
    carpeta_sesion = SESIONES_DIR / sesion_cod
    preg_path = carpeta_sesion / "preguntas.json"
    res_path = carpeta_sesion / "resultados-participantes.json"

    if not preg_path.exists():
        print(f"No existe la sesión '{sesion_cod}' en {SESIONES_DIR}.")
        return

    preg_data = cargar_json(preg_path)
    res_data = cargar_json(res_path) if res_path.exists() else {
        "sesion": sesion_cod,
        "estado": "en_progreso",
        "registros": {}
    }

    print("\nParticipantes disponibles:")
    for idx, p in enumerate(participantes, start=1):
        print(f"  {idx}. {p['nombre']} ({p['id']})")

    sel = input("Selecciona el número del participante que va a responder: ").strip()
    try:
        participante = participantes[int(sel) - 1]
    except (ValueError, IndexError):
        print("Selección inválida.")
        return

    pid = participante["id"]
    pnombre = participante["nombre"]
    preguntas = preg_data.get("preguntas", [])

    respuestas = []
    errores_detalle = []
    aciertos = 0
    errores = 0

    print(f"\nIniciando {preg_data.get('titulo', sesion_cod)} para {pnombre} ({len(preguntas)} ítems)\n")

    for preg in preguntas:
        num = preg["numero"]
        item_id = preg["id"]
        eje = preg["eje"]
        enunciado = preg["enunciado"]
        opciones = preg["opciones"]
        correcta = preg["respuesta_correcta"].upper()

        print(f"[{num}/{len(preguntas)}] ({item_id} | {eje})")
        print(enunciado)
        print("Opciones:", ", ".join(opciones))

        while True:
            ans = input("Tu respuesta (A/B/C/D): ").strip().upper()
            if ans in opciones:
                break
            print("Ingresa una opción válida:", ", ".join(opciones))

        respuestas.append({"id": item_id, "respuesta": ans, "correcta": correcta})

        if ans == correcta:
            aciertos += 1
            print("-> ¡Correcto! (+1 punto)\n")
        else:
            errores += 1
            explicacion = obtener_explicacion_item(carpeta_sesion, num, item_id)
            print(f"-> Incorrecto. Respuesta correcta: {correcta}")
            print(f"   {explicacion}")
            motivo = input("   ¿Por qué crees que fallaste? (opcional, Enter para omitir): ").strip()
            errores_detalle.append({
                "id": item_id,
                "eje": eje,
                "respuesta_dada": ans,
                "respuesta_correcta": correcta,
                "motivo": motivo
            })
            print("")

    res_data["estado"] = "completada_parcial"
    res_data.setdefault("registros", {})[pid] = {
        "fecha_registro": datetime.now().strftime("%Y-%m-%d %H:%M"),
        "respuestas": respuestas,
        "errores_detalle": errores_detalle,
        "aciertos": aciertos,
        "errores": errores
    }
    guardar_json(res_path, res_data)
    recalcular_sumatoria()

    resumen = cargar_json(RESUMEN_PATH)
    acum = resumen["por_participante"][pid]
    print("=========================================")
    print(f"Resumen de {pnombre} en {sesion_cod}: {aciertos}/{len(preguntas)} aciertos")
    print(f"Sumatoria acumulada total: {acum['aciertos_acumulados']} puntos ({acum['porcentaje_actual']}%)")
    print("=========================================\n")


if __name__ == "__main__":
    ejecutar_sesion_interactiva()
