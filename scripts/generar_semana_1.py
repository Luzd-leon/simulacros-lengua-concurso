import json
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent
SESIONES_DIR = BASE_DIR / "sesiones"

SESIONES_SEMANA_1 = [
    {
        "codigo": "sesion-01",
        "titulo": "Sesión 01 (Día 1) - Comprensión Textual, Pragmática y Casos de Aula",
        "eje": "lengua_castellana_disciplinar",
        "items": [
            ("LC-01", "lengua_castellana_disciplinar", "Un editorial sobre lectura digital en secundaria afirma: 'Leer en pantalla no reduce la atención; la fragmenta cuando el lector carece de estrategias de autorregulación'. ¿Cuál es la tesis central?", ["A", "B", "C", "D"], "B", "Distingue entre el soporte digital y la falta de estrategias de autorregulación lectora."),
            ("LC-02", "lengua_castellana_disciplinar", "En la oración '¿Podrías pasarme el informe antes de las tres?', desde la pragmática, la petición indirecta cumple principalmente una función:", ["A", "B", "C", "D"], "C", "Usa una forma interrogativa para solicitar una acción de manera cortés y efectiva en el contexto."),
            ("LC-03", "lengua_castellana_disciplinar", "¿Qué conector lógico es más adecuado para introducir una objeción que matiza lo dicho antes sin anularlo del todo?", ["A", "B", "C", "D"], "A", "Los conectores adversativos restrictivos (como 'sin embargo' o 'no obstante') matizan o contrastan parcialmente."),
            ("PED-01", "pedagogia_didactica_y_casos", "En grado 8.º, varios estudiantes comprenden la idea literal de un cuento pero no captan la ironía. ¿Qué intervención didáctica favorece el paso a la lectura inferencial?", ["A", "B", "C", "D"], "D", "Modelar pistas contextuales, contrastar lo dicho con la intención del enunciador y guiar preguntas de inferencia."),
            ("PED-02", "pedagogia_didactica_y_casos", "Aplicando Diseño Universal para el Aprendizaje (DUA) en producción escrita, ofrecer elegir entre ensayo, crónica o podcast argumentativo responde a:", ["A", "B", "C", "D"], "B", "Múltiples formas de acción y expresión, permitiendo demostrar comprensión y argumentación por distintos medios."),
            ("PED-03", "pedagogia_didactica_y_casos", "Durante la revisión de borradores en un proyecto de aula, el docente entrega retroalimentación descriptiva centrada en criterios previos. Esto corresponde a:", ["A", "B", "C", "D"], "A", "Evaluación formativa orientada a mejorar el proceso antes de la calificación final."),
            ("NOR-01", "normatividad_educativa_y_proceso", "El régimen de carrera y escalafón docente de ingreso mediante concurso de méritos en el sector oficial colombiano está regulado principalmente por:", ["A", "B", "C", "D"], "C", "El Decreto Ley 1278 de 2002 regula el Estatuto de Profesionalización Docente."),
            ("NOR-02", "normatividad_educativa_y_proceso", "Según las reglas de los procesos de selección de la CNSC, los documentos de formación y experiencia válidos para requisitos o antecedentes deben haberse causado a más tardar:", ["A", "B", "C", "D"], "B", "Hasta la fecha de cierre de inscripciones definida para la respectiva modalidad en SIMO."),
            ("CB-01", "competencias_basicas_y_lectura_critica", "Si un argumento concluye que 'todos los textos argumentativos son objetivos porque citan fuentes', ¿cuál es la falla lógica principal?", ["A", "B", "C", "D"], "D", "Citar fuentes no garantiza neutralidad ni ausencia de postura o sesgo en la argumentación."),
            ("CB-02", "competencias_basicas_y_lectura_critica", "Si en un simulacro de 40 preguntas un aspirante acierta el 75% y en el siguiente acierta 34 de 40, ¿cómo cambia su rendimiento?", ["A", "B", "C", "D"], "A", "Pasa de 30/40 (75%) a 34/40 (85%), aumentando en 4 preguntas correctas (+10 puntos porcentuales).")
        ]
    },
    {
        "codigo": "sesion-02",
        "titulo": "Sesión 02 (Día 2) - Sintaxis, Cohesión Textual y Convivencia Escolar",
        "eje": "lengua_castellana_disciplinar",
        "items": [
            ("LC-04", "lengua_castellana_disciplinar", "¿En qué caso el uso de la coma cambia el sentido proposicional de la oración?", ["A", "B", "C", "D"], "B", "La coma explicativa vs. restrictiva delimita si se refiere a todo el grupo o a un subconjunto."),
            ("LC-05", "lengua_castellana_disciplinar", "La cohesión léxica mediante repetición sinonímica o hiperonimia sirve principalmente para:", ["A", "B", "C", "D"], "C", "Mantener el hilo referencial sin caer en repeticiones mecánicas pesadas."),
            ("LC-06", "lengua_castellana_disciplinar", "En un texto expositivo, la progresión temática de tema constante se caracteriza porque:", ["A", "B", "C", "D"], "A", "Un mismo tema base reaparece y recibe distintos remas o informaciones nuevas."),
            ("PED-04", "pedagogia_didactica_y_casos", "Un estudiante de 7.º bloquea su escritura cuando le piden 'redactar tres páginas de una vez'. ¿Qué estrategia pedagógica resulta más pertinente?", ["A", "B", "C", "D"], "D", "Andamiaje por etapas: lluvia de ideas, esquema breve, borradores cortos y revisión guiada."),
            ("PED-05", "pedagogia_didactica_y_casos", "Si un estudiante con dificultades de atención necesita consignas claras y fragmentadas, el docente debe:", ["A", "B", "C", "D"], "B", "Entregar instrucciones breves, secuenciadas y verificables, acompañando el inicio de la tarea."),
            ("PED-06", "pedagogia_didactica_y_casos", "Frente a un desacuerdo verbal entre dos compañeros durante un debate en clase, el enfoque pedagógico más formativo es:", ["A", "B", "C", "D"], "A", "Detener la descalificación, reconducir hacia argumentos basados en evidencias y promover escucha activa."),
            ("NOR-02B", "normatividad_educativa_y_proceso", "El Manual de Funciones, Requisitos y Competencias para Directivos Docentes y Docentes del sector oficial fue adoptado mediante:", ["A", "B", "C", "D"], "C", "La Resolución MEN No. 003842 de 2022 (con sus actos modificatorios y disposiciones vigentes)."),
            ("NOR-03", "normatividad_educativa_y_proceso", "La Ley General de Educación en Colombia corresponde a:", ["A", "B", "C", "D"], "B", "La Ley 115 de 1994 establece las normas generales del servicio público educativo."),
            ("CB-03", "competencias_basicas_y_lectura_critica", "Cuando un autor reconoce un contraargumento y luego muestra sus límites, su estrategia retórica busca:", ["A", "B", "C", "D"], "D", "Fortalecer la credibilidad y solidez del razonamiento al anticipar objeciones."),
            ("CB-04", "competencias_basicas_y_lectura_critica", "Si un curso de 30 estudiantes reduce de 12 a 6 los que tienen dificultades de lectura literal, ¿qué porcentaje de estudiantes superó esa dificultad en el grupo?", ["A", "B", "C", "D"], "A", "Pasaron de 12 a 6 (6 estudiantes menos), lo que equivale al 20% del total de 30 estudiantes.")
        ]
    },
    {
        "codigo": "sesion-03",
        "titulo": "Sesión 03 (Día 3) - Literatura, Figuras Retóricas y Planeación Curricular",
        "eje": "lengua_castellana_disciplinar",
        "items": [
            ("LC-07", "lengua_castellana_disciplinar", "Cuando un poema atribuye sentimientos humanos a la lluvia o al viento que 'lloran sobre el tejado', predomina:", ["A", "B", "C", "D"], "B", "La prosopopeya o personificación asigna rasgos humanos a entidades inanimadas."),
            ("LC-08", "lengua_castellana_disciplinar", "En narratología, un narrador homodiegético que relata desde el interior de la historia pero sin omnisciencia absoluta se diferencia del heterodiegético porque:", ["A", "B", "C", "D"], "C", "Participa como personaje o testigo dentro del mundo narrado, con perspectiva situada."),
            ("LC-09", "lengua_castellana_disciplinar", "El diálogo intertextual ocurre cuando un texto:", ["A", "B", "C", "D"], "A", "Retoma, transforma, parodia o conversa explícita o implícitamente con otros textos previos."),
            ("PED-07", "pedagogia_didactica_y_casos", "Al articular Estándares Básicos de Competencias y DBA en una unidad de Lengua Castellana, el docente debe:", ["A", "B", "C", "D"], "D", "Alinear metas de aprendizaje, evidencias y actividades con el desarrollo progresivo de las competencias del lenguaje."),
            ("PED-08", "pedagogia_didactica_y_casos", "En un proyecto de periodismo escolar en grado 9.º, contrastar noticias de distintos medios desarrolla principalmente:", ["A", "B", "C", "D"], "B", "Lectura crítica, detección de sesgos, selección de fuentes y postura argumentativa."),
            ("PED-09", "pedagogia_didactica_y_casos", "Si al cerrar una secuencia didáctica la mayoría no domina la estructura del texto argumentativo, la decisión más coherente es:", ["A", "B", "C", "D"], "A", "Replantear una intervención de refuerzo focalizada en los puntos críticos antes de avanzar."),
            ("NOR-04", "normatividad_educativa_y_proceso", "El Decreto Único Reglamentario del Sector Educación en Colombia es el:", ["A", "B", "C", "D"], "C", "Decreto 1075 de 2015, que compila la reglamentación del sector educativo."),
            ("NOR-05", "normatividad_educativa_y_proceso", "En el proceso de selección para Bogotá D.C. (Acuerdo No. 270 de 2026), la inscripción y consulta de la OPEC se gestionan en:", ["A", "B", "C", "D"], "B", "La plataforma SIMO de la Comisión Nacional del Servicio Civil (CNSC)."),
            ("CB-05", "competencias_basicas_y_lectura_critica", "Si un texto sostiene que una medida es justa solo porque la aprobó la mayoría, sin examinar derechos fundamentales, incurre en:", ["A", "B", "C", "D"], "D", "Apelación a la popularidad o mayoría como criterio suficiente de justicia o verdad."),
            ("CB-06", "competencias_basicas_y_lectura_critica", "Una sesión de estudio dura 50 minutos: 60% se dedica a práctica de preguntas y el resto a repaso de errores. ¿Cuántos minutos van a repaso de errores?", ["A", "B", "C", "D"], "A", "El 40% restante de 50 minutos equivale a 20 minutos.")
        ]
    },
    {
        "codigo": "sesion-04",
        "titulo": "Sesión 04 (Día 4) - Semántica, Argumentación y Casos de Evaluación",
        "eje": "lengua_castellana_disciplinar",
        "items": [
            ("LC-10", "lengua_castellana_disciplinar", "La polisemia se distingue de la homonimia principalmente porque en la polisemia:", ["A", "B", "C", "D"], "B", "Existe un vínculo semántico o derivación de sentido entre los significados de una misma palabra."),
            ("LC-11", "lengua_castellana_disciplinar", "En un texto argumentativo, una garantía o respaldo sirve para:", ["A", "B", "C", "D"], "C", "Justificar el paso de los datos o evidencias hacia la tesis o conclusión planteada."),
            ("LC-12", "lengua_castellana_disciplinar", "El registro formal académico se caracteriza por:", ["A", "B", "C", "D"], "A", "Precisión léxica, sintaxis estructurada y adecuación a contextos institucionales o especializados."),
            ("PED-10", "pedagogia_didactica_y_casos", "Una rúbrica analítica resulta especialmente útil para evaluar ensayos porque:", ["A", "B", "C", "D"], "D", "Desagrega criterios específicos (tesis, argumentos, cohesión, norma) con niveles descriptivos claros."),
            ("PED-11", "pedagogia_didactica_y_casos", "Si un estudiante con movilidad o desplazamiento irregular retoma el curso a mitad de periodo, la práctica pedagógica más adecuada es:", ["A", "B", "C", "D"], "B", "Diagnóstico rápido, actividades modulares esenciales y acompañamiento focalizado sin excluirlo."),
            ("PED-12", "pedagogia_didactica_y_casos", "Cuando un estudiante copia literalmente un párrafo de internet sin citar, el abordaje formativo inicial debe incluir:", ["A", "B", "C", "D"], "A", "Explicar el sentido de la autoría y el citado, y exigir reelaboración con paráfrasis y referencia."),
            ("NOR-06", "normatividad_educativa_y_proceso", "Superado el concurso y nombrado en el cargo docente bajo el Decreto Ley 1278 de 2002, el ingreso formal a la carrera exige superar:", ["A", "B", "C", "D"], "C", "El período de prueba y las respectivas evaluaciones establecidas en la norma."),
            ("NOR-07", "normatividad_educativa_y_proceso", "La etapa de Verificación de Requisitos Mínimos (VRM) en un concurso de méritos tiene como propósito:", ["A", "B", "C", "D"], "B", "Comprobar que el aspirante cumple los requisitos exigidos para el empleo según la OPEC y el Acuerdo."),
            ("CB-07", "competencias_basicas_y_lectura_critica", "Si un ensayo presenta dos premisas verdaderas pero la conclusión no se sigue lógicamente de ellas, el problema radica en:", ["A", "B", "C", "D"], "D", "La validez inferencial del razonamiento, independientemente de la veracidad aislada de las premisas."),
            ("CB-08", "competencias_basicas_y_lectura_critica", "Dos participantes resuelven 20 preguntas: P1 acierta 15 y P2 acierta 17. ¿Cuál es la diferencia porcentual entre ambos en esa prueba?", ["A", "B", "C", "D"], "A", "P1 obtiene 75% y P2 obtiene 85%, una diferencia de 10 puntos porcentuales (2 preguntas).")
        ]
    },
    {
        "codigo": "sesion-05",
        "titulo": "Sesión 05 (Día 5) - Discurso, Oralidad, Inclusión y Casos Situacionales",
        "eje": "pedagogia_didactica_y_casos",
        "items": [
            ("LC-13", "lengua_castellana_disciplinar", "En el análisis del discurso, la modalización de un enunciado (uso de adverbios, verbos modales o adjetivos valorativos) revela:", ["A", "B", "C", "D"], "B", "La actitud, certeza, duda o valoración del hablante frente a lo que enuncia."),
            ("LC-14", "lengua_castellana_disciplinar", "Al planear una exposición oral argumentativa en secundaria, el ensayo previo y la estructuración de ideas claves fortalecen:", ["A", "B", "C", "D"], "C", "La fluidez, la coherencia expositiva y la adecuación al auditorio."),
            ("LC-15", "lengua_castellana_disciplinar", "La deíxis (pronombres, demostrativos y adverbios de tiempo/lugar) depende del contexto enunciativo porque:", ["A", "B", "C", "D"], "A", "Su referente cambia según quién habla, a quién se dirige y dónde o cuándo ocurre el acto comunicativo."),
            ("PED-13", "pedagogia_didactica_y_casos", "Para fomentar la participación oral de estudiantes tímidos en clase de Lengua Castellana, conviene:", ["A", "B", "C", "D"], "D", "Crear dinámicas graduales (parejas o pequeños grupos) antes de pasar a intervenciones plenarias."),
            ("PED-14", "pedagogia_didactica_y_casos", "Si un padre de familia cuestiona una calificación argumentando que su hijo 'siempre ha sido bueno para leer', el docente debe:", ["A", "B", "C", "D"], "B", "Dialogar con serenidad, mostrar evidencias objetivas y criterios de evaluación, y acordar apoyos."),
            ("PED-15", "pedagogia_didactica_y_casos", "Integrar herramientas digitales o recursos multimodales en el aula tiene sentido pedagógico cuando:", ["A", "B", "C", "D"], "A", "Potencian la comprensión, la expresión o el análisis crítico alineados con el propósito didáctico."),
            ("NOR-08", "normatividad_educativa_y_proceso", "En los concursos docentes, la prueba psicotécnica tiene carácter:", ["A", "B", "C", "D"], "C", "Clasificatorio, evaluando rasgos, actitudes y adecuación al perfil y contexto educativo."),
            ("NOR-09", "normatividad_educativa_y_proceso", "La valoración de antecedentes en el concurso docente evalúa principalmente:", ["A", "B", "C", "D"], "B", "Formación académica adicional y experiencia relacionada, conforme a los topes y reglas del Anexo Técnico."),
            ("CB-09", "competencias_basicas_y_lectura_critica", "Cuando un texto usa una analogía para explicar un fenómeno complejo, la analogía funciona mejor si:", ["A", "B", "C", "D"], "D", "Las similitudes relevantes entre ambos casos superan las diferencias que alterarían la conclusión."),
            ("CB-10", "competencias_basicas_y_lectura_critica", "Si una semana tiene 7 sesiones de 10 preguntas y al día 5 ya se completaron 50 preguntas, ¿qué porcentaje de la meta semanal se ha ejecutado?", ["A", "B", "C", "D"], "A", "50 de 70 preguntas equivalen a aproximadamente el 71,43% (5/7 de la semana).")
        ]
    },
    {
        "codigo": "sesion-06",
        "titulo": "Sesión 06 (Día 6) - Tipologías Textuales, Ortografía Funcional y Gestión de Aula",
        "eje": "lengua_castellana_disciplinar",
        "items": [
            ("LC-16", "lengua_castellana_disciplinar", "Un texto que explica las causas y consecuencias de un fenómeno histórico de manera objetiva y ordenada corresponde primordialmente a:", ["A", "B", "C", "D"], "B", "La secuencia o tipología expositivo-explicativa."),
            ("LC-17", "lengua_castellana_disciplinar", "La tilde diacrítica se emplea para:", ["A", "B", "C", "D"], "C", "Diferenciar palabras o formas tónicas y átonas que se escriben igual (como 'tú/tu', 'él/el', 'sí/si')."),
            ("LC-18", "lengua_castellana_disciplinar", "En un párrafo bien construido, la oración temática cumple el papel de:", ["A", "B", "C", "D"], "A", "Presentar el núcleo conceptual o idea rectora que las demás oraciones desarrollan o precisan."),
            ("PED-16", "pedagogia_didactica_y_casos", "Si un estudiante entrega un texto con ideas potentes pero múltiples errores ortográficos que dificultan su lectura, el docente debe:", ["A", "B", "C", "D"], "D", "Valorar el contenido y guiar una fase de corrección ortográfica específica con reglas focalizadas."),
            ("PED-17", "pedagogia_didactica_y_casos", "Diseñar actividades que conecten la lectura con contextos cercanos a los estudiantes (música, relatos locales, medios) favorece:", ["A", "B", "C", "D"], "B", "El aprendizaje significativo y la motivación intrínseca hacia la lectura y la escritura."),
            ("PED-18", "pedagogia_didactica_y_casos", "Ante un conflicto grupal recurrente en el aula, el plan de acción más sólido combina:", ["A", "B", "C", "D"], "A", "Acuerdos claros de convivencia, diálogo restaurativo y seguimiento pedagógico constante."),
            ("NOR-10", "normatividad_educativa_y_proceso", "El proyecto educativo institucional (PEI) y el manual de convivencia son instrumentos centrales de:", ["A", "B", "C", "D"], "C", "La organización y autonomía escolar en el marco de la Ley 115 de 1994 y su reglamentación."),
            ("NOR-11", "normatividad_educativa_y_proceso", "Antes de inscribirse en SIMO, es indispensable verificar en la OPEC:", ["A", "B", "C", "D"], "B", "El código del empleo, denominación, vacantes, funciones y requisitos mínimos exigidos."),
            ("CB-11", "competencias_basicas_y_lectura_critica", "Si un autor afirma que 'ninguna estrategia de lectura funciona si el estudiante no lee por gusto', una crítica sólida consistiría en:", ["A", "B", "C", "D"], "D", "Mostrar que el hábito y la comprensión pueden desarrollarse mediante mediación y propósito incluso antes del gusto espontáneo."),
            ("CB-12", "competencias_basicas_y_lectura_critica", "Si en 6 sesiones de 10 preguntas un participante suma 46 aciertos en total, su promedio por sesión es de:", ["A", "B", "C", "D"], "A", "46 dividido entre 6 equivale a 7,67 aciertos por sesión (76,67%).")
        ]
    },
    {
        "codigo": "sesion-07",
        "titulo": "Sesión 07 (Día 7) - Integración Semana 1: Disciplina, Pedagogía, Norma y Análisis",
        "eje": "lengua_castellana_disciplinar",
        "items": [
            ("LC-19", "lengua_castellana_disciplinar", "Cuando un texto literario emplea ironía sostenida, el lector debe:", ["A", "B", "C", "D"], "B", "Contrastarse el sentido literal aparente con el sentido implícito o crítico sugerido por el contexto."),
            ("LC-20", "lengua_castellana_disciplinar", "La anáfora y la catáfora son mecanismos de cohesión gramatical que operan mediante:", ["A", "B", "C", "D"], "C", "La remisión a elementos ya mencionados (anáfora) o que se mencionarán enseguida (catáfora)."),
            ("LC-21", "lengua_castellana_disciplinar", "En la argumentación, una falacia ad hominem ocurre cuando se ataca:", ["A", "B", "C", "D"], "A", "A la persona que sostiene el argumento en lugar de refutar las razones o evidencias del argumento."),
            ("PED-19", "pedagogia_didactica_y_casos", "Para cerrar una unidad didáctica de comprensión lectora con mirada metacognitiva, conviene pedir a los estudiantes que:", ["A", "B", "C", "D"], "D", "Identifiquen qué estrategias les sirvieron más, dónde tuvieron tropiezos y cómo resolverán retos similares."),
            ("PED-20", "pedagogia_didactica_y_casos", "Cuando dos docentes de Lengua Castellana unifican criterios de evaluación de producción textual en el mismo grado, logran:", ["A", "B", "C", "D"], "B", "Mayor equidad, coherencia curricular y claridad en las expectativas para los estudiantes."),
            ("PED-21", "pedagogia_didactica_y_casos", "Si un estudiante responde con inseguridad pero acierta en el razonamiento, la retroalimentación docente debe:", ["A", "B", "C", "D"], "A", "Validar la solidez de su razonamiento y reforzar su confianza para argumentar con claridad."),
            ("NOR-12", "normatividad_educativa_y_proceso", "Las reglas vinculantes de cada convocatoria docente (fechas, pruebas, ponderaciones y requisitos específicos) están fijadas en:", ["A", "B", "C", "D"], "C", "El respectivo Acuerdo de convocatoria, su Anexo Técnico y la OPEC registrada en SIMO."),
            ("NOR-13", "normatividad_educativa_y_proceso", "La prueba de aptitudes y competencias básicas en el proceso de selección docente tiene carácter:", ["A", "B", "C", "D"], "B", "Eliminatorio, conforme a las reglas del Acuerdo y del Anexo Técnico del proceso."),
            ("CB-13", "competencias_basicas_y_lectura_critica", "Si una conclusión general se apoya en un único ejemplo aislado o no representativo, se comete:", ["A", "B", "C", "D"], "D", "Generalización apresurada a partir de una muestra insuficiente o sesgada."),
            ("CB-14", "competencias_basicas_y_lectura_critica", "Al finalizar la Semana 1 (70 preguntas), si un aspirante logra 56 aciertos totales, su porcentaje acumulado semanal es:", ["A", "B", "C", "D"], "A", "56 dividido entre 70 equivale exactamente al 80% de aciertos.")
        ]
    }
]

for ses in SESIONES_SEMANA_1:
    carpeta = SESIONES_DIR / ses["codigo"]
    preguntas_obj = []
    explicaciones_lines = [
        f"# Explicaciones y Retroalimentación - {ses['titulo']}",
        "",
        "Usa esta guía cada vez que tú o el segundo participante fallen una pregunta o tengan duda en la justificación.",
        ""
    ]

    for idx, (pid, eje, enunciado, opciones, correcta, explicacion) in enumerate(ses["items"], start=1):
        preguntas_obj.append({
            "numero": idx,
            "id": pid,
            "eje": eje,
            "enunciado": enunciado,
            "opciones": opciones,
            "respuesta_correcta": correcta
        })
        explicaciones_lines.append(f"## {idx}. {pid} — Respuesta correcta: **{correcta}**")
        explicaciones_lines.append(f"- **Eje:** `{eje}`")
        explicaciones_lines.append(f"- **Enunciado:** {enunciado}")
        explicaciones_lines.append(f"- **Por qué es la {correcta}:** {explicacion}")
        explicaciones_lines.append("- **Si te equivocaste:** revisa el concepto clave arriba y anota en tu bitácora qué distractor te confundió.")
        explicaciones_lines.append("")

    with open(carpeta / "preguntas.json", "w", encoding="utf-8") as f:
        json.dump({
            "sesion": ses["codigo"],
            "titulo": ses["titulo"],
            "total_preguntas": len(preguntas_obj),
            "preguntas": preguntas_obj
        }, f, ensure_ascii=False, indent=2)

    with open(carpeta / "explicaciones.md", "w", encoding="utf-8") as f:
        f.write("\n".join(explicaciones_lines))

    resultados_obj = {
        "sesion": ses["codigo"],
        "estado": "pendiente",
        "registros": {
            "p1": { "respuestas": [], "errores_detalle": [], "aciertos": 0, "errores": 0 },
            "p2": { "respuestas": [], "errores_detalle": [], "aciertos": 0, "errores": 0 }
        }
    }
    with open(carpeta / "resultados-participantes.json", "w", encoding="utf-8") as f:
        json.dump(resultados_obj, f, ensure_ascii=False, indent=2)

print("Semana 1 generada con éxito: 7 sesiones y 70 preguntas para 2 participantes.")
