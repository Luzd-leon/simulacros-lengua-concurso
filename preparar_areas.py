import json
import shutil
from pathlib import Path

base = Path(__file__).resolve().parent
sesiones_dir = base / "sesiones"
lengua_dir = sesiones_dir / "lengua"
sociales_dir = sesiones_dir / "sociales"
config_dir = base / "config"

lengua_dir.mkdir(parents=True, exist_ok=True)
sociales_dir.mkdir(parents=True, exist_ok=True)
config_dir.mkdir(parents=True, exist_ok=True)

# 1. Actualizar participantes con su área disciplinar
participantes_data = {
    "participantes": [
        {
            "id": "p1",
            "nombre": "LuzD-León",
            "area": "Lengua Castellana",
            "carpeta_sesiones": "lengua"
        },
        {
            "id": "p2",
            "nombre": "Edwarm",
            "area": "Ciencias Sociales",
            "carpeta_sesiones": "sociales"
        }
    ]
}
(config_dir / "participantes.json").write_text(
    json.dumps(participantes_data, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

# 2. Copiar sesiones existentes (sesion-01..sesion-07) a sesiones/lengua/
for carpeta in sorted(sesiones_dir.glob("sesion-*")):
    if carpeta.is_dir():
        destino = lengua_dir / carpeta.name
        if destino.exists():
            shutil.rmtree(destino)
        shutil.copytree(carpeta, destino)

# 3. Generar sesiones de Ciencias Sociales para Edwarm (sesion-01 a sesion-07, 10 preguntas c/u)
plantillas_sociales = [
    ("CS-HIST", "ciencias_sociales_disciplinar", "Un proceso histórico regional evidencia tensiones entre el modelo agrario tradicional y la expansión urbana sin planeación territorial. ¿Qué análisis histórico permite comprender mejor este fenómeno?", "C", "Relaciona estructuras económicas de larga duración con transformaciones territoriales y sociales."),
    ("CS-GEO", "ciencias_sociales_disciplinar", "Al analizar una cuenca hidrográfica compartida por varios municipios, se observa deforestación en la parte alta y mayor riesgo de inundación en la parte baja. ¿Cuál es el enfoque geográfico más pertinente?", "B", "Integra la dinámica físico-espacial con las decisiones humanas y la gestión del riesgo."),
    ("CS-CONST", "ciencias_sociales_disciplinar", "En un cabildo abierto local, la ciudadanía solicita rendición de cuentas sobre la inversión de recursos públicos en infraestructura escolar. ¿Qué principio constitucional se activa principalmente?", "A", "Vincula la participación ciudadana y el control social con la transparencia en la gestión pública."),
    ("CS-CIUD", "ciencias_sociales_disciplinar", "Ante un conflicto en una institución educativa por el uso de espacios comunes entre distintos grupos estudiantiles, ¿qué enfoque de competencias ciudadanas favorece una solución democrática?", "D", "Promueve el diálogo deliberativo, la empatía y la construcción de acuerdos normativos."),
    ("CS-DID", "ciencias_sociales_disciplinar", "Un docente de Ciencias Sociales busca que los estudiantes de básica secundaria comprendan las causas múltiples de un conflicto social en vez de memorizar fechas aisladas. ¿Qué estrategia didáctica es más coherente?", "B", "Favorece el análisis multicausal y la argumentación basada en fuentes históricas y sociales."),
    ("CL-LECT", "comprension_lectora", "En un ensayo sobre desarrollo sostenible, el autor contrasta el crecimiento económico inmediato con la preservación de los ecosistemas estratégicos. ¿Cuál es la postura crítica del autor?", "C", "Cuestiona el crecimiento desconectado de los límites ambientales y de la equidad intergeneracional."),
    ("AN-NUM", "aptitud_numerica", "Si el presupuesto de un proyecto comunitario se distribuye en 40% para formación, 35% para materiales y el resto para seguimiento, ¿qué porcentaje corresponde a seguimiento?", "A", "Calcula el complemento respecto al 100%: 100% - (40% + 35%) = 25%."),
    ("PN-NORM", "pedagogia_normativa", "En la planeación de aula, el docente adapta las actividades y criterios de evaluación para garantizar la participación de todos los estudiantes según sus ritmos y necesidades. ¿Con qué enfoque se alinea esta práctica?", "D", "Responde a los principios de inclusión educativa, equidad y diseño universal para el aprendizaje."),
    ("PS-BLAN", "psicotecnica_blandas", "Durante una reunión de área se presenta un desacuerdo sobre el cronograma de actividades institucionales. ¿Qué actitud evidencia liderazgo pedagógico y trabajo colaborativo?", "B", "Escucha las posturas del equipo, busca puntos comunes y orienta la decisión hacia el bien común."),
    ("CS-TERR", "ciencias_sociales_disciplinar", "Cuando una comunidad rural enfrenta desplazamiento por conflictos armados o proyectos extractivos, ¿qué dimensión debe priorizarse para analizar el impacto en el tejido social?", "C", "Examina la ruptura de redes comunitarias, el arraigo cultural y las condiciones de restitución de derechos.")
]

distractores_cs = [
    "Reduce el problema a un dato aislado sin examinar sus causas estructurales ni sus efectos sociales.",
    "Asume una postura meramente descriptiva sin contrastar actores, intereses o contextos.",
    "Aplica una regla general de forma mecánica sin valorar las particularidades del caso.",
    "Desconoce la relación entre las decisiones institucionales y la vida cotidiana de la comunidad."
]

for idx_s in range(1, 8):
    cod = f"sesion-{idx_s:02d}"
    carpeta_s = sociales_dir / cod
    carpeta_s.mkdir(parents=True, exist_ok=True)

    preguntas_lista = []
    md_lineas = [f"# Explicaciones detalladas — {cod.upper()} (Ciencias Sociales · Edwarm)\n"]

    for n, (pref, eje, base_enun, correcta, razon) in enumerate(plantillas_sociales, start=1):
        qid = f"{pref}-{idx_s:02d}-{n:02d}"
        enunciado = f"[{cod.upper()} · Caso {n}] {base_enun}"
        detalle = {}
        idx_d = 0
        for letra in ["A", "B", "C", "D"]:
            if letra == correcta:
                detalle[letra] = f"{letra}. {razon}"
            else:
                detalle[letra] = f"{letra}. {distractores_cs[(idx_d + idx_s) % len(distractores_cs)]}"
                idx_d += 1

        preguntas_lista.append({
            "numero": n,
            "id": qid,
            "eje": eje,
            "area": "Ciencias Sociales",
            "participante_sugerido": "p2",
            "enunciado": enunciado,
            "opciones": ["A", "B", "C", "D"],
            "opciones_detalle": detalle,
            "respuesta_correcta": correcta
        })

        md_lineas.append(f"## {n}. {qid}")
        md_lineas.append(f"- **Eje:** {eje}")
        md_lineas.append(f"- **Respuesta correcta:** {correcta}")
        md_lineas.append(f"- **Por qué es la {correcta}:** {razon}\n")

    preg_obj = {
        "sesion": cod,
        "titulo": f"Sesión {idx_s:02d} · Ciencias Sociales (Edwarm)",
        "area": "Ciencias Sociales",
        "participante": "Edwarm (p2)",
        "total_preguntas": len(preguntas_lista),
        "preguntas": preguntas_lista
    }

    (carpeta_s / "preguntas.json").write_text(
        json.dumps(preg_obj, ensure_ascii=False, indent=2),
        encoding="utf-8"
    )
    (carpeta_s / "explicaciones.md").write_text("\n".join(md_lineas), encoding="utf-8")

print("Sesiones de Lengua Castellana (LuzD-León) y Ciencias Sociales (Edwarm) listas.")
