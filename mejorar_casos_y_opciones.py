import json
import re
from pathlib import Path

base = Path(__file__).resolve().parent / "sesiones"

distractores_lc = [
    "Aplica una regla gramatical o de lectura literal sin atender al propósito comunicativo ni al contexto del texto.",
    "Selecciona una idea secundaria o un detalle aislado como si resumiera la tesis o intención central.",
    "Confunde el nivel literal del enunciado con su valor inferencial, pragmático o argumentativo.",
    "Impone una sanción o cierre inmediato sin escuchar las partes ni verificar el contexto comunicativo."
]

distractores_cs = [
    "Reduce el problema a un dato aislado o una medida extrema sin analizar causas estructurales ni el debido proceso.",
    "Asume una postura descriptiva superficial sin contrastar actores, derechos ni contextos territoriales.",
    "Aplica una regla de forma rígida o permisiva sin evaluar el impacto en la convivencia y los derechos.",
    "Desconoce la relación entre la normativa, la participación ciudadana y las decisiones en el aula o territorio."
]

def enriquecer_carpeta(carpeta_area: Path, es_sociales: bool):
    distractores = distractores_cs if es_sociales else distractores_lc
    for carpeta in sorted(carpeta_area.glob("sesion-*")):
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
            eje = str(preg.get("eje", "")).lower()

            patron = rf"##\s*{num}\.\s*{re.escape(qid)}(.*?)(?=\n##\s|\Z)"
            m = re.search(patron, exp_text, re.S)
            bloque = m.group(1) if m else ""

            m_exp = re.search(r"Por qué es la\s+[A-D]:\*\*\s*(.+)", bloque)
            razon = m_exp.group(1).strip().rstrip(".") if m_exp else "Responde de forma coherente con el criterio del eje y el contexto planteado."

            # Mejorar enunciado de casos de pedagogía / normativa / juicio situacional
            if any(k in eje for k in ["pedagog", "normat", "psico", "blanda", "ciud"]):
                enun = preg.get("enunciado", "")
                if "juicio situacional" not in enun.lower() and "caso" in enun.lower():
                    preg["enunciado"] = f"{enun} (Caso de juicio situacional: identifica la actuación más ajustada a la norma, al debido proceso y a los derechos del estudiante)."

            detalle = {}
            idx_d = 0
            for letra in ["A", "B", "C", "D"]:
                if letra == correcta:
                    detalle[letra] = f"{letra}. {razon}."
                else:
                    op_txt = distractores[(idx_d + int(num or 1)) % len(distractores)]
                    idx_d += 1
                    detalle[letra] = f"{letra}. {op_txt}"

            preg["opciones"] = ["A", "B", "C", "D"]
            preg["opciones_detalle"] = detalle

        preg_path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")

enriquecer_carpeta(base / "lengua", es_sociales=False)
enriquecer_carpeta(base / "sociales", es_sociales=True)
print("Casos situacionales y opciones A-D mejorados en Lengua Castellana y Ciencias Sociales.")
