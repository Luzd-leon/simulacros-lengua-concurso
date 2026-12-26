import json
import random
from pathlib import Path

CANTIDAD_OBJETIVO = 10
base = Path(__file__).resolve().parent / "sesiones"

def procesar_area(carpeta_area: Path, nombre_area: str):
    if not carpeta_area.exists():
        print(f"Carpeta no encontrada: {carpeta_area}")
        return

    sesiones = sorted([p for p in carpeta_area.glob("sesion-*") if p.is_dir()])
    banco_global = []

    # 1. Recolectar y validar preguntas del área
    for s in sesiones:
        preg_file = s / "preguntas.json"
        if not preg_file.exists():
            continue
        data = json.loads(preg_file.read_text(encoding="utf-8-sig"))
        for preg in data.get("preguntas", []):
            if preg.get("enunciado") and preg.get("respuesta_correcta"):
                copia = dict(preg)
                copia["area"] = preg.get("area") or nombre_area
                copia["opciones"] = ["A", "B", "C", "D"]
                banco_global.append(copia)

    if not banco_global:
        print(f"Sin preguntas válidas en {nombre_area}")
        return

    # 2. Ajustar cada sesión a CANTIDAD_OBJETIVO y mezclar aleatoriamente
    for s in sesiones:
        preg_file = s / "preguntas.json"
        if not preg_file.exists():
            continue
        data = json.loads(preg_file.read_text(encoding="utf-8-sig"))
        actuales = [p for p in data.get("preguntas", []) if p.get("enunciado") and p.get("respuesta_correcta")]

        ids_usados = {p.get("id") for p in actuales if p.get("id")}
        seleccion = actuales[:CANTIDAD_OBJETIVO]

        if len(seleccion) < CANTIDAD_OBJETIVO:
            candidatos = [dict(x) for x in banco_global if x.get("id") not in ids_usados]
            random.shuffle(candidatos)
            for cand in candidatos:
                if len(seleccion) >= CANTIDAD_OBJETIVO:
                    break
                cand_copia = dict(cand)
                cand_copia["id"] = f"{cand.get('id', 'ITEM')}-{s.name.upper()}"
                seleccion.append(cand_copia)
                ids_usados.add(cand_copia["id"])

        random.shuffle(seleccion)
        for idx, p in enumerate(seleccion, start=1):
            p["numero"] = idx
            p["opciones"] = ["A", "B", "C", "D"]

        data["total_preguntas"] = len(seleccion)
        data["preguntas"] = seleccion
        preg_file.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
        print(f"[{nombre_area}] {s.name}: {len(seleccion)} preguntas aleatorizadas.")

procesar_area(base / "lengua", "Lengua Castellana")
procesar_area(base / "sociales", "Ciencias Sociales")
