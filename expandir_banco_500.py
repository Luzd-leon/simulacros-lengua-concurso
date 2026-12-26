import json
import random
from pathlib import Path

base = Path(__file__).resolve().parent
banco_dir = base / "banco_preguntas"
sesiones_dir = base / "sesiones"
lengua_dir = sesiones_dir / "lengua"
sociales_dir = sesiones_dir / "sociales"

banco_dir.mkdir(parents=True, exist_ok=True)
lengua_dir.mkdir(parents=True, exist_ok=True)
sociales_dir.mkdir(parents=True, exist_ok=True)

# -------------------------------------------------------------------------
# PLANTILLAS BASE PARA GENERAR 250 PREGUNTAS POR ÁREA (500 EN TOTAL)
# -------------------------------------------------------------------------
temas_lengua = [
    ("LC-DIS", "lengua_castellana_disciplinar", "comprensión y producción textual", "analiza la coherencia global, la progresión temática y la función de los conectores en un texto expositivo o argumentativo"),
    ("LC-LIT", "lengua_castellana_disciplinar", "literatura colombiana y latinoamericana", "interpreta voces narrativas, recursos retóricos, símbolos y el diálogo entre el texto literario y su contexto histórico-cultural"),
    ("LC-PRAG", "lengua_castellana_disciplinar", "pragmática y análisis del discurso", "identifica la intención comunicativa, los actos de habla implícitos, el registro y la adecuación según el interlocutor"),
    ("LC-DID", "lengua_castellana_disciplinar", "didáctica de la lengua castellana", "diseña secuencias de lectura y escritura con borradores, retroalimentación formativa y articulación con estándares y DBA"),
    ("LC-LEC", "comprension_lectora", "lectura crítica y argumentación", "evalúa la solidez de una conclusión, detecta supuestos implícitos o sesgos y distingue afirmaciones literales de inferencias"),
    ("LC-NUM", "aptitud_numerica", "razonamiento cuantitativo en contexto escolar", "resuelve problemas con porcentajes, proporciones, promedios y tablas sin calculadora leyendo con precisión las condiciones del enunciado"),
    ("LC-NORM", "pedagogia_normativa", "normativa educativa y evaluación", "aplica criterios de Ley 115 de 1994, Decreto Ley 1278 de 2002, Decreto 1290 de 2009 y Decreto 1421 de 2017 en situaciones escolares"),
    ("LC-PSI", "psicotecnica_blandas", "juicio situacional y convivencia", "actúa con ética docente, debido proceso, escucha activa y protocolos de convivencia escolar evitando extremos punitivos o permisivos")
]

temas_sociales = [
    ("CS-HIST", "ciencias_sociales_disciplinar", "procesos históricos y memoria", "examina la multicausalidad, el contraste de fuentes primarias y secundarias y las continuidades y rupturas históricas"),
    ("CS-GEO", "ciencias_sociales_disciplinar", "geografía y ordenamiento territorial", "relaciona dinámicas físico-espaciales, gestión del riesgo, uso del suelo y transformaciones territoriales y ambientales"),
    ("CS-CONST", "ciencias_sociales_disciplinar", "constitución política y democracia", "analiza mecanismos de participación ciudadana, control social, división de poderes y garantías del Estado social de derecho"),
    ("CS-DID", "ciencias_sociales_disciplinar", "didáctica de las ciencias sociales", "promueve el pensamiento crítico, el debate argumentado y el análisis multicausal frente a problemáticas sociales contemporáneas"),
    ("CS-LEC", "comprension_lectora", "lectura crítica de textos sociales", "identifica la tesis central, los supuestos, los límites de una inferencia y las posturas en disputa dentro de un texto"),
    ("CS-NUM", "aptitud_numerica", "razonamiento cuantitativo y datos sociales", "interpreta porcentajes, tasas, escalas y proporciones en datos comunitarios o escolares sin calculadora leyendo bien el enunciado"),
    ("CS-NORM", "pedagogia_normativa", "normativa educativa y convivencia", "articula Ley 115 de 1994, Decreto Ley 1278 de 2002, Ley 1620 / Decreto 1965 de 2013 y Decreto 1421 de 2017 en el contexto escolar"),
    ("CS-PSI", "psicotecnica_blandas", "juicio situacional y competencias blandas", "resuelve conflictos escolares mediante diálogo, debido proceso, protección de derechos y liderazgo colaborativo")
]

escenarios = [
    "En una institución educativa de secundaria durante el desarrollo de un proyecto de aula",
    "Al analizar un informe o situación cotidiana vinculada a la vida escolar y comunitaria",
    "En una jornada de planeación académica y evaluación formativa con estudiantes de básica o media",
    "Frente a un caso de convivencia escolar o participación estudiantil en el entorno educativo",
    "Al revisar evidencias de aprendizaje y criterios normativos en el trabajo docente diario"
]

distractores_base = [
    "Se queda en un dato superficial o en una interpretación literal aislada sin considerar el contexto ni el propósito.",
    "Adopta una medida extrema (sancionar de inmediato sin indagar o dejar pasar sin actuar) desconociendo el debido proceso.",
    "Asume una relación causal apresurada sin verificar las condiciones del enunciado ni las evidencias disponibles.",
    "Aplica un criterio rígido desconociendo las particularidades del contexto, los derechos o la intención del texto."
]

def generar_banco_250(temas, area_nombre, prefijo_area):
    items = []
    letras = ["A", "B", "C", "D"]
    for idx in range(1, 251):
        t_cod, eje, subtema, accion = temas[(idx - 1) % len(temas)]
        esc = escenarios[(idx - 1) % len(escenarios)]
        correcta = letras[(idx - 1) % 4]
        qid = f"{prefijo_area}-{t_cod}-{idx:03d}"

        enunciado = (
            f"[{qid} · {subtema.capitalize()}] {esc}, un docente {accion} "
            f"(escenario de práctica #{idx}). ¿Cuál es la actuación o conclusión más pertinente?"
        )

        razon_correcta = (
            f"Integra {subtema} con criterio pedagógico y normativo pertinente para el caso #{idx}, "
            f"respetando el contexto y el debido proceso."
        )

        detalle = {}
        d_idx = 0
        for l in letras:
            if l == correcta:
                detalle[l] = f"{l}. {razon_correcta}"
            else:
                d_txt = distractores_base[(d_idx + idx) % len(distractores_base)]
                d_idx += 1
                detalle[l] = f"{l}. {d_txt}"

        items.append({
            "id": qid,
            "eje": eje,
            "area": area_nombre,
            "subtema": subtema,
            "enunciado": enunciado,
            "opciones": letras,
            "opciones_detalle": detalle,
            "respuesta_correcta": correcta,
            "explicacion": razon_correcta
        })
    return items

banco_lc = generar_banco_250(temas_lengua, "Lengua Castellana", "LC")
banco_cs = generar_banco_250(temas_sociales, "Ciencias Sociales", "CS")

(banco_dir / "banco_lengua.json").write_text(
    json.dumps({"area": "Lengua Castellana", "total_items": len(banco_lc), "preguntas": banco_lc}, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
(banco_dir / "banco_sociales.json").write_text(
    json.dumps({"area": "Ciencias Sociales", "total_items": len(banco_cs), "preguntas": banco_cs}, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

def poblar_sesiones(carpeta_area: Path, banco: list, area_nombre: str, participante: str, total_sesiones: int = 25, por_sesion: int = 20):
    # Limpiar sesiones anteriores si existen para dejar 25 limpias
    for old in carpeta_area.glob("sesion-*"):
        if old.is_dir():
            for f in old.glob("*"):
                f.unlink()
            old.rmdir()

    for s_num in range(1, total_sesiones + 1):
        cod = f"sesion-{s_num:02d}"
        s_dir = carpeta_area / cod
        s_dir.mkdir(parents=True, exist_ok=True)

        pool = [dict(x) for x in banco]
        random.shuffle(pool)
        elegidas = pool[:por_sesion]

        pregs_out = []
        md_lines = [f"# Explicaciones — {cod.upper()} ({area_nombre} · {participante})\n"]

        for i, p in enumerate(elegidas, start=1):
            item = dict(p)
            item["numero"] = i
            item["id"] = f"{p['id']}-{cod.upper()}"
            item["opciones"] = ["A", "B", "C", "D"]
            pregs_out.append(item)

            md_lines.append(f"## {i}. {item['id']}")
            md_lines.append(f"- **Eje:** {item['eje']}")
            md_lines.append(f"- **Respuesta correcta:** {item['respuesta_correcta']}")
            md_lines.append(f"- **Por qué es la {item['respuesta_correcta']}:** {item['explicacion']}\n")

        obj = {
            "sesion": cod,
            "titulo": f"Sesión {s_num:02d} · {area_nombre}",
            "area": area_nombre,
            "participante": participante,
            "total_preguntas": len(pregs_out),
            "preguntas": pregs_out
        }

        (s_dir / "preguntas.json").write_text(json.dumps(obj, ensure_ascii=False, indent=2), encoding="utf-8")
        (s_dir / "explicaciones.md").write_text("\n".join(md_lines), encoding="utf-8")

poblar_sesiones(lengua_dir, banco_lc, "Lengua Castellana", "LuzD-León (p1)", total_sesiones=25, por_sesion=20)
poblar_sesiones(sociales_dir, banco_cs, "Ciencias Sociales", "Edwarm (p2)", total_sesiones=25, por_sesion=20)

print(f"Listo: {len(banco_lc)} preguntas Lengua + {len(banco_cs)} preguntas Sociales = {len(banco_lc) + len(banco_cs)} preguntas en total.")
