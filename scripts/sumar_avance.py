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

    print("Sumatoria actualizada correctamente.")


if __name__ == "__main__":
    recalcular_sumatoria()
