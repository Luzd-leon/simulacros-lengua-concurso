import json
import re
from pathlib import Path

base = Path(__file__).resolve().parent / "sesiones"

distractores = [
    "Interpreta el enunciado de forma literal sin considerar la intención comunicativa ni el contexto.",
    "Toma un detalle secundario del texto como si fuera la tesis o regla principal.",
    "Confunde el plano literal con el plano inferencial o pragmático del lenguaje.",
    "Asigna una función discursiva distinta a la que cumple el enunciado en su contexto."
]

actualizadas = 0

for carpeta in sorted(base.glob("sesion-*")):
    preg_path = carpeta / "preguntas.json"
    exp_path = carpeta / "explicaciones.md"
    if not preg_path.exists():
        continue

    data = json.loads(preg_path.read_text(encoding="utf-8-sig"))
    exp_text = exp_path.read_text(encoding="utf-8-sig") if exp_path.exists() else ""

    for preg in data.get("preguntas", []):
        num = preg.get("numero")
        qid = preg.get("id", "")
        correcta = str(preg.get("respuesta_correcta", "A")).strip().upper()

        patron = rf"##\s*{num}\.\s*{re.escape(qid)}(.*?)(?=\n##\s|\Z)"
        m = re.search(patron, exp_text, re.S)
        bloque = m.group(1) if m else ""

        m_exp = re.search(r"Por qué es la\s+[A-D]:\*\*\s*(.+)", bloque)
        razon = m_exp.group(1).strip() if m_exp else f"Respuesta adecuada para el eje {preg.get('eje', 'Lengua Castellana')}."
        if not razon.endswith("."):
            razon += "."

        detalle = {}
        idx_d = 0
        for letra in ["A", "B", "C", "D"]:
            if letra == correcta:
                detalle[letra] = f"{letra}. {razon}"
            else:
                detalle[letra] = f"{letra}. {distractores[idx_d % len(distractores)]}"
                idx_d += 1

        preg["opciones_detalle"] = detalle
        preg["opciones"] = ["A", "B", "C", "D"]

    preg_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
    actualizadas += 1

print(f"Sesiones actualizadas: {actualizadas}")
