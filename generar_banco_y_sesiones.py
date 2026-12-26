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

# ---------------------------------------------------------
# 1. BANCO AMPLIO DE LENGUA CASTELLANA (LuzD-León)
# ---------------------------------------------------------
banco_lengua = [
    {
        "id": "LC-DIS-01",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "En un texto argumentativo sobre políticas de lectura en educación básica, el autor sostiene que entregar libros sin mediación pedagógica ni tiempos reales de lectura reproduce la desigualdad cultural. ¿Qué función cumple este planteamiento dentro del texto?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Presenta un dato estadístico neutro sin postura valorativa.",
            "B": "B. Formula una tesis crítica que cuestiona una solución parcial del problema.",
            "C": "C. Resume la biografía del autor y el contexto editorial de la obra.",
            "D": "D. Impone una sanción administrativa a las instituciones escolares."
        },
        "respuesta_correcta": "B",
        "explicacion": "Cuestiona el supuesto de que basta con dotar materiales sin acompañamiento didáctico ni condiciones de práctica, delimitando la tesis central del argumento."
    },
    {
        "id": "LC-DIS-02",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "En la situación comunicativa '¿No crees que ya es hora de revisar los acuerdos de convivencia con los estudiantes?', ¿qué valor pragmático predomina?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Una pregunta de información pura sobre la hora del reloj.",
            "B": "B. Una exhortación indirecta para promover la revisión participativa de una norma.",
            "C": "C. Una definición lexicográfica de la palabra convivencia.",
            "D": "D. Una orden unilateral sin posibilidad de réplica."
        },
        "respuesta_correcta": "B",
        "explicacion": "Bajo la forma de pregunta retórica/indirecta, el hablante busca movilizar una acción colectiva y deliberativa frente a las normas escolares."
    },
    {
        "id": "LC-DIS-03",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "Al analizar una novela hispanoamericana contemporánea que alterna voces narrativas y fragmentos de cartas, un docente busca que los estudiantes de noveno grado comprendan el sentido de esa estructura. ¿Qué aspecto literario resulta clave?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. La polifonía y la fragmentación como recursos que construyen perspectivas múltiples.",
            "B": "B. La rima consonante obligatoria en cada párrafo narrativo.",
            "C": "C. La sustitución de los personajes por cuadros estadísticos.",
            "D": "D. La eliminación de cualquier relación entre forma y significado."
        },
        "respuesta_correcta": "A",
        "explicacion": "La pluralidad de voces y formas textuales en la narrativa moderna articula tensiones, memorias y puntos de vista que enriquecen el sentido del relato."
    },
    {
        "id": "LC-DIS-04",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "En el enunciado 'Aunque el informe presentaba datos sólidos, la conclusión omitió las variables socioeconómicas del sector', ¿qué relación lógico-discursiva establece el conector 'Aunque'?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Una relación de causa-efecto directa e inevitable.",
            "B": "B. Una concesión que reconoce un aspecto favorable pero introduce una objeción.",
            "C": "C. Una enumeración cronológica de pasos de laboratorio.",
            "D": "D. Una repetición literal de la misma idea sin matiz."
        },
        "respuesta_correcta": "B",
        "explicacion": "El nexo concesivo 'aunque' admite la solidez de los datos, pero señala una limitación relevante en la conclusión."
    },
    {
        "id": "LC-DIS-05",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "Un estudiante de octavo grado escribe un texto expositivo pero encadena oraciones largas con comas donde deberían ir puntos o conectores claros. ¿Qué intervención didáctica favorece mayor autonomía en su producción escrita?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Corregir todas las comas en silencio y devolver el texto sin comentarios.",
            "B": "B. Analizar juntos fragmentos del borrador para relacionar puntuación, pausas y sentido.",
            "C": "C. Prohibirle redactar textos de más de dos líneas durante el año.",
            "D": "D. Calificar únicamente la extensión total del escrito."
        },
        "respuesta_correcta": "B",
        "explicacion": "La revisión guiada sobre el propio borrador ayuda a comprender que los signos de puntuación organizan las ideas y facilitan la lectura."
    },
    {
        "id": "LC-DIS-06",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "En un debate escolar sobre redes sociales y lenguaje juvenil, un participante afirma: 'Los jóvenes que usan abreviaturas en chats no saben expresarse en ningún registro'. ¿Qué debilidad argumentativa presenta esta afirmación?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Generaliza indebidamente a partir de un registro informal hacia toda la competencia lingüística.",
            "B": "B. Distingue con precisión entre registro coloquial y registro académico.",
            "C": "C. Aporta evidencia verificable sobre todos los hablantes del país.",
            "D": "D. Evita cualquier término valorativo."
        },
        "respuesta_correcta": "A",
        "explicacion": "La adecuación del lenguaje depende del contexto y del género discursivo; usar códigos rápidos en mensajería no anula la capacidad de variar de registro."
    },
    {
        "id": "LC-DIS-07",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "Al trabajar poesía modernista o lírica en secundaria, ¿qué propósito formativo resulta más coherente con el enfoque comunicativo y lector?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Memorizar fechas de nacimiento sin leer ni interpretar los poemas.",
            "B": "B. Interpretar imágenes, metáforas y ritmos a partir de la experiencia de lectura.",
            "C": "C. Reducir el poema a un listado de palabras desconocidas sin contexto.",
            "D": "D. Evaluar solo la velocidad de lectura en voz alta."
        },
        "respuesta_correcta": "B",
        "explicacion": "La lectura literaria formativa conecta las figuras retóricas y el lenguaje simbólico con la construcción de sentido del lector."
    },
    {
        "id": "LC-DIS-08",
        "eje": "lengua_castellana_disciplinar",
        "enunciado": "En la frase 'La comisión entregó los resultados que había solicitado el consejo académico', ¿qué función cumple el pronombre relativo 'que'?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Introduce una subordinada adjetiva/de relativo que especifica cuáles resultados se entregaron.",
            "B": "B. Funciona como interjección exclamativa.",
            "C": "C. Marca un tiempo futuro en el verbo 'entregó'.",
            "D": "D. Reemplaza el nombre del colegio por una cifra."
        },
        "respuesta_correcta": "A",
        "explicacion": "Encabeza la oración de relativo vinculada al antecedente 'los resultados' dentro de la estructura sintáctica."
    },
    # Comprensión lectora
    {
        "id": "LC-LEC-01",
        "eje": "comprension_lectora",
        "enunciado": "Lee el fragmento: 'En una encuesta escolar, los estudiantes que leían 20 minutos diarios obtuvieron mayor puntaje en comprensión inferencial que quienes no tenían ese hábito, aunque el estudio no controló el nivel de lectura en el hogar'. ¿Cuál es la conclusión más prudente?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Existe una asociación favorable, pero no puede afirmarse causalidad exclusiva sin controlar otras variables.",
            "B": "B. El hábito en el hogar no influye en ningún caso en la comprensión lectora.",
            "C": "C. Leer 20 minutos garantiza por sí solo el puntaje máximo en cualquier prueba.",
            "D": "D. Los resultados de la encuesta son falsos por definición."
        },
        "respuesta_correcta": "A",
        "explicacion": "La lectura crítica exige distinguir entre correlación/asociación observada y causalidad cuando hay variables no controladas."
    },
    {
        "id": "LC-LEC-02",
        "eje": "comprension_lectora",
        "enunciado": "Si un editorial señala que 'evaluar únicamente con pruebas de selección múltiple empobrece la escritura argumentativa', ¿qué supuesto subyace a esa afirmación?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Lo que no se evalúa o se practica en la escuela tiende a recibir menor atención en la enseñanza.",
            "B": "B. Los estudiantes no deben leer textos argumentativos en secundaria.",
            "C": "C. La ortografía carece de importancia en cualquier texto.",
            "D": "D. Las pruebas objetivas son ilegales en Colombia."
        },
        "respuesta_correcta": "A",
        "explicacion": "El argumento supone que las prácticas evaluativas orientan el énfasis pedagógico y las oportunidades de escritura de los estudiantes."
    },
    {
        "id": "LC-LEC-03",
        "eje": "comprension_lectora",
        "enunciado": "En un texto expositivo sobre bilingüismo y repertorios lingüísticos, el autor aclara que alternar lenguas o variedades no es señal de confusión mental. ¿Cuál es el propósito retórico de esa aclaración?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Refutar un preconcepto frecuente para sostener una mirada rigurosa del fenómeno.",
            "B": "B. Cerrar el texto con una anécdota humorística sin relación con el tema.",
            "C": "C. Cambiar de tema hacia la historia de la imprenta.",
            "D": "D. Presentar una fórmula matemática."
        },
        "respuesta_correcta": "A",
        "explicacion": "Desmonta una idea errónea común para dar paso a una explicación fundamentada."
    },
    # Aptitud numérica / razonamiento cuantitativo
    {
        "id": "LC-NUM-01",
        "eje": "aptitud_numerica",
        "enunciado": "En una biblioteca escolar hay 120 libros de literatura: el 25% son de narrativa, el 40% de poesía y el resto de teatro. ¿Cuántos libros de teatro hay?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. 42 libros de teatro (35% de 120).",
            "B": "B. 30 libros de teatro (25% de 120).",
            "C": "C. 48 libros de teatro (40% de 120).",
            "D": "D. 78 libros de teatro."
        },
        "respuesta_correcta": "A",
        "explicacion": "El porcentaje restante es 100% - (25% + 40%) = 35%. El 35% de 120 es 0,35 × 120 = 42."
    },
    {
        "id": "LC-NUM-02",
        "eje": "aptitud_numerica",
        "enunciado": "Si 3 grupos de 30 estudiantes entregan en promedio 4 borradores cada uno en un taller de escritura, ¿cuántos borradores se revisan en total?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. 360 borradores (90 estudiantes × 4 borradores).",
            "B": "B. 120 borradores (30 estudiantes × 4 borradores).",
            "C": "C. 94 borradores (90 + 4).",
            "D": "D. 270 borradores."
        },
        "respuesta_correcta": "A",
        "explicacion": "Primero se halla el total de estudiantes: 3 × 30 = 90; luego se multiplica por 4: 90 × 4 = 360."
    },
    # Pedagogía y normativa
    {
        "id": "LC-PED-01",
        "eje": "pedagogia_normativa",
        "enunciado": "Un estudiante con discapacidad presenta dificultades para organizar textos escritos extensos. Según el enfoque de educación inclusiva y el PIAR (Decreto 1421 de 2017), ¿qué actuación es pertinente en el aula?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Establecer ajustes razonables como esquemas visuales, apoyos graduados y criterios claros sin bajar el propósito formativo.",
            "B": "B. Excluirlo de las actividades de escritura y asignarle copiar el diccionario.",
            "C": "C. Exigirle exactamente el mismo formato sin ningún apoyo ni seguimiento.",
            "D": "D. Remitirlo fuera del aula sin coordinar con orientación ni familia."
        },
        "respuesta_correcta": "A",
        "explicacion": "Los ajustes razonables garantizan el acceso y la participación efectiva respetando el derecho a la educación inclusiva."
    },
    {
        "id": "LC-PED-02",
        "eje": "pedagogia_normativa",
        "enunciado": "En el marco de la evaluación formativa y el Decreto 1290 de 2009, ¿qué práctica aporta mayor información para mejorar el aprendizaje durante el periodo académico?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Retroalimentar criterios específicos en borradores y producciones para que el estudiante corrija y avance.",
            "B": "B. Aplicar un único examen memorístico al final del año sin retroalimentación.",
            "C": "C. Cambiar las reglas de evaluación sin informar a estudiantes ni familias.",
            "D": "D. Usar la calificación como castigo disciplinario."
        },
        "respuesta_correcta": "A",
        "explicacion": "La evaluación formativa orienta al estudiante sobre qué logró, qué debe ajustar y cómo mejorar antes del cierre."
    },
    {
        "id": "LC-PED-03",
        "eje": "pedagogia_normativa",
        "enunciado": "Ante un caso de ciberacoso o agresión verbal reiterada entre estudiantes en redes sociales escolares, ¿qué marco orienta la ruta de atención integral y la convivencia escolar?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. La Ley 1620 de 2013 y su Decreto reglamentario 1965 de 2013, junto con el manual de convivencia.",
            "B": "B. Una sanción improvisada sin activar protocolos ni informar a las instancias correspondientes.",
            "C": "C. Ignorar el hecho por ocurrir fuera del salón de clases.",
            "D": "D. Exponer públicamente a los implicados frente a toda la institución."
        },
        "respuesta_correcta": "A",
        "explicacion": "La Ley 1620 de 2013 y el Decreto 1965 de 2013 regulan la convivencia escolar, la prevención y las rutas de atención."
    },
    # Psicotécnica / competencias blandas
    {
        "id": "LC-PSI-01",
        "eje": "psicotecnica_blandas",
        "enunciado": "Un acudiente reclama de forma exaltada por la nota de su hijo en Lengua Castellana. ¿Cuál es la respuesta profesional más adecuada desde el juicio situacional?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Mantener la calma, escuchar el motivo del reclamo, mostrar las evidencias y criterios de evaluación y acordar un plan de mejora.",
            "B": "B. Responder con tono agresivo y cerrar la puerta sin escuchar.",
            "C": "C. Modificar la nota sin justificación solo para evitar el malestar inmediato.",
            "D": "D. Culpar al estudiante frente al acudiente sin revisar los criterios."
        },
        "respuesta_correcta": "A",
        "explicacion": "Combina escucha asertiva, transparencia en los criterios pedagógicos y orientación constructiva."
    }
]

# ---------------------------------------------------------
# 2. BANCO AMPLIO DE CIENCIAS SOCIALES (Edwarm)
# ---------------------------------------------------------
banco_sociales = [
    {
        "id": "CS-DIS-01",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "Al estudiar un proceso de colonización y cambio en el uso del suelo en una región colombiana, ¿qué análisis integra mejor la perspectiva de las Ciencias Sociales?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Examinar la interacción entre dinámicas económicas, tenencia de la tierra, actores sociales y transformaciones ambientales.",
            "B": "B. Listar únicamente nombres de gobernantes sin relacionarlos con el territorio.",
            "C": "C. Asumir que los cambios territoriales ocurren al azar sin relación con políticas o economía.",
            "D": "D. Ignorar los impactos en las comunidades locales."
        },
        "respuesta_correcta": "A",
        "explicacion": "Las Ciencias Sociales abordan los fenómenos territoriales mediante la multicausalidad histórica, económica, ambiental y social."
    },
    {
        "id": "CS-DIS-02",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "En un debate sobre ordenamiento territorial y gestión del riesgo en laderas urbanas, ¿qué decisión preventiva es más coherente desde la geografía crítica y la gestión del riesgo?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Identificar zonas de amenaza por remoción en masa, proteger rondas hídricas y articular prevención con comunidades.",
            "B": "B. Autorizar construcciones sin estudios de suelo para acelerar la urbanización.",
            "C": "C. Actuar solo después de que ocurra una emergencia sin medidas preventivas.",
            "D": "D. Considerar que las inundaciones o deslizamientos son inevitables e imprevisibles."
        },
        "respuesta_correcta": "A",
        "explicacion": "La gestión del riesgo parte de reconocer vulnerabilidades, amenazas y condiciones del territorio para prevenir daños."
    },
    {
        "id": "CS-DIS-03",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "Según la Constitución Política de Colombia, ¿cuál es el sentido central de mecanismos como el cabildo abierto o la consulta popular en la democracia participativa?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Ampliar la incidencia directa de la ciudadanía en asuntos públicos de interés local o nacional más allá del voto periódico.",
            "B": "B. Reemplazar el Estado de derecho por decisiones arbitrarias sin control legal.",
            "C": "C. Limitar la participación exclusivamente a funcionarios del nivel central.",
            "D": "D. Anular los derechos fundamentales de las minorías."
        },
        "respuesta_correcta": "A",
        "explicacion": "La democracia participativa promueve la deliberación pública, el control social y la intervención ciudadana en decisiones colectivas."
    },
    {
        "id": "CS-DIS-04",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "Un docente de Ciencias Sociales quiere que los estudiantes analicen fuentes primarias y secundarias sobre un conflicto social del siglo XX. ¿Qué criterio metodológico es fundamental?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Contrastar autoría, fecha, intencionalidad y contexto de cada fuente antes de extraer conclusiones.",
            "B": "B. Tomar la primera fuente encontrada en internet como verdad absoluta sin verificar su origen.",
            "C": "C. Evitar cualquier contraste entre testimonios distintos.",
            "D": "D. Reducir el estudio histórico a copiar definiciones de enciclopedia."
        },
        "respuesta_correcta": "A",
        "explicacion": "La crítica de fuentes permite identificar sesgos, puntos de vista y alcances de cada testimonio histórico."
    },
    {
        "id": "CS-DIS-05",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "Al analizar las relaciones entre globalización económica y economías regionales, ¿qué tensión suele presentarse en territorios rurales?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Oportunidades de integración a mercados frente a riesgos de desplazamiento de cultivos locales o dependencia de precios externos.",
            "B": "B. Ausencia total de vínculos entre comercio internacional y producción local.",
            "C": "C. Homogeneidad absoluta de ingresos en todas las regiones del país.",
            "D": "D. Desaparición de cualquier vínculo entre economía y política."
        },
        "respuesta_correcta": "A",
        "explicacion": "Los procesos de integración económica generan efectos desiguales según la capacidad productiva y las condiciones institucionales de cada territorio."
    },
    {
        "id": "CS-DIS-06",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "En una actividad de competencias ciudadanas, dos grupos de estudiantes defienden posturas opuestas sobre un proyecto ambiental escolar. ¿Qué práctica fortalece la cultura democrática?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Argumentar con evidencias, escuchar al otro sin descalificarlo y buscar acuerdos basados en el bien común.",
            "B": "B. Imponer la postura por gritos o burlas hacia quien piensa distinto.",
            "C": "C. Suspender el diálogo apenas surja una diferencia de opinión.",
            "D": "D. Exigir que todos piensen idéntico antes de iniciar la discusión."
        },
        "respuesta_correcta": "A",
        "explicacion": "La deliberación democrática se basa en el respeto, la argumentación y la búsqueda de soluciones colectivas."
    },
    {
        "id": "CS-DIS-07",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "Al estudiar los procesos de urbanización acelerada en América Latina durante el siglo XX, ¿qué factor explica en buena medida el crecimiento de barrios periféricos?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. La migración del campo a la ciudad vinculada a cambios agrarios, búsqueda de empleo y acceso desigual a vivienda formal.",
            "B": "B. La ausencia total de población en las ciudades hasta el siglo XXI.",
            "C": "C. Una ley que prohibía vivir en zonas rurales.",
            "D": "D. El descenso constante de la población urbana."
        },
        "respuesta_correcta": "A",
        "explicacion": "La urbanización latinoamericana estuvo marcada por flujos migratorios internos y retos de planeación urbana e inclusión."
    },
    {
        "id": "CS-DIS-08",
        "eje": "ciencias_sociales_disciplinar",
        "enunciado": "¿Cuál es el aporte principal del enfoque de derechos humanos al análisis de conflictos sociales y memoria histórica en el aula?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Ubicar la dignidad humana, la verdad, la justicia y la no repetición como referentes éticos y normativos.",
            "B": "B. Justificar la vulneración de derechos cuando se busca un resultado rápido.",
            "C": "C. Silenciar los testimonios de las víctimas para evitar debates.",
            "D": "D. Limitar el tema a una fecha cívica sin análisis crítico."
        },
        "respuesta_correcta": "A",
        "explicacion": "El enfoque de derechos orienta la comprensión de los impactos humanos y fomenta una ciudadanía crítica y solidaria."
    },
    # Comprensión lectora
    {
        "id": "CS-LEC-01",
        "eje": "comprension_lectora",
        "enunciado": "Lee el texto: 'Un municipio aumentó su cobertura de acueducto del 70% al 88% en cinco años, pero la continuidad del servicio sigue siendo intermitente en las veredas más altas'. ¿Qué se infiere correctamente?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Ampliar la cobertura no resuelve por sí sola las brechas de calidad o continuidad en zonas de difícil acceso.",
            "B": "B. El servicio de agua es continuo las 24 horas en todas las veredas del municipio.",
            "C": "C. La cobertura disminuyó durante los cinco años mencionados.",
            "D": "D. Las veredas altas no forman parte del municipio."
        },
        "respuesta_correcta": "A",
        "explicacion": "El texto muestra un avance en cobertura cuantitativa junto con una limitación persistente en la continuidad del servicio."
    },
    {
        "id": "CS-LEC-02",
        "eje": "comprension_lectora",
        "enunciado": "En un artículo sobre participación juvenil, el autor afirma: 'No basta con crear consejos estudiantiles si sus propuestas no son escuchadas ni tramitadas'. ¿Cuál es la idea central?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. La participación real exige incidencia efectiva y respuesta institucional, no solo instancias formales.",
            "B": "B. Los consejos estudiantiles deben eliminarse por ley.",
            "C": "C. Los jóvenes no tienen interés en los asuntos escolares.",
            "D": "D. Las propuestas estudiantiles siempre deben aprobarse sin análisis."
        },
        "respuesta_correcta": "A",
        "explicacion": "Señala que la existencia formal de un mecanismo no garantiza participación efectiva si carece de incidencia."
    },
    {
        "id": "CS-LEC-03",
        "eje": "comprension_lectora",
        "enunciado": "Si un informe histórico advierte que 'interpretar el pasado exclusivamente con categorías morales actuales puede generar anacronismos', ¿qué previene el autor?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Proyectar acríticamente conceptos o valores de hoy sobre épocas con otros marcos sociales y culturales.",
            "B": "B. Utilizar mapas o cronologías en las clases de historia.",
            "C": "C. Leer documentos escritos en español.",
            "D": "D. Estudiar procesos de más de diez años."
        },
        "respuesta_correcta": "A",
        "explicacion": "El anacronismo ocurre al trasladar categorías presentes a contextos pasados sin atender a sus condiciones históricas."
    },
    # Aptitud numérica / razonamiento cuantitativo
    {
        "id": "CS-NUM-01",
        "eje": "aptitud_numerica",
        "enunciado": "De 200 votantes consultados en un simulacro electoral escolar, el 45% apoyó la propuesta 1, el 30% la propuesta 2 y el resto votó en blanco. ¿Cuántos votos en blanco hubo?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. 50 votos en blanco (25% de 200).",
            "B": "B. 90 votos en blanco (45% de 200).",
            "C": "C. 60 votos en blanco (30% de 200).",
            "D": "D. 150 votos en blanco."
        },
        "respuesta_correcta": "A",
        "explicacion": "El voto en blanco corresponde al 100% - (45% + 30%) = 25%. El 25% de 200 es 50."
    },
    {
        "id": "CS-NUM-02",
        "eje": "aptitud_numerica",
        "enunciado": "Un mapa está a escala donde 2 cm representan 15 km reales. ¿Cuántos kilómetros reales representan 6 cm en el mapa?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. 45 km (6 cm es el triple de 2 cm; 3 × 15 km = 45 km).",
            "B": "B. 30 km.",
            "C": "C. 90 km.",
            "D": "D. 15 km."
        },
        "respuesta_correcta": "A",
        "explicacion": "Existe proporcionalidad directa: si la distancia en el mapa se multiplica por 3, la distancia real también se multiplica por 3."
    },
    # Pedagogía y normativa
    {
        "id": "CS-PED-01",
        "eje": "pedagogia_normativa",
        "enunciado": "¿Cuál de las siguientes normas colombianas regula de manera directa el Sistema Nacional de Convivencia Escolar y la ruta de atención integral?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Ley 1620 de 2013 y Decreto 1965 de 2013.",
            "B": "B. Código Nacional de Tránsito únicamente.",
            "C": "C. Norma técnica de contabilidad bancaria.",
            "D": "D. Reglamento interno de aduanas."
        },
        "respuesta_correcta": "A",
        "explicacion": "La Ley 1620 de 2013 y el Decreto 1965 de 2013 establecen el marco de convivencia escolar, prevención y rutas de atención."
    },
    {
        "id": "CS-PED-02",
        "eje": "pedagogia_normativa",
        "enunciado": "En un colegio, el consejo académico y el consejo directivo revisan criterios de promoción y evaluación escolar. ¿Con qué norma se relaciona principalmente este tema?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Decreto 1290 de 2009 (evaluación del aprendizaje y promoción de estudiantes).",
            "B": "B. Ley de tránsito terrestre.",
            "C": "C. Estatuto tributario nacional.",
            "D": "D. Ley de propiedad horizontal."
        },
        "respuesta_correcta": "A",
        "explicacion": "El Decreto 1290 de 2009 reglamenta la evaluación del aprendizaje y promoción en educación básica y media."
    },
    {
        "id": "CS-PED-03",
        "eje": "pedagogia_normativa",
        "enunciado": "Para garantizar la participación de un estudiante con discapacidad visual en una actividad de cartografía social, ¿qué acción es más acertada según el Decreto 1421 de 2017?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Implementar ajustes razonables como mapas táctiles/relieve, descripciones verbales claras y trabajo colaborativo.",
            "B": "B. Darle una calificación baja por no poder leer un mapa visual pequeño.",
            "C": "C. Sacarlo de la clase mientras los demás hacen la actividad.",
            "D": "D. Exigirle realizar la tarea sin ningún apoyo."
        },
        "respuesta_correcta": "A",
        "explicacion": "El enfoque inclusivo y el PIAR buscan eliminar barreras mediante ajustes razonables pertinentes."
    },
    # Psicotécnica / competencias blandas
    {
        "id": "CS-PSI-01",
        "eje": "psicotecnica_blandas",
        "enunciado": "Durante una jornada escolar, surge una discusión acalorada entre dos estudiantes por un malentendido en un juego. ¿Cuál es la actuación más adecuada del docente?",
        "opciones": ["A", "B", "C", "D"],
        "opciones_detalle": {
            "A": "A. Intervenir con serenidad para separar el conflicto, escuchar las versiones por separado y promover el diálogo reparador y el debido proceso.",
            "B": "B. Gritar para imponer silencio y aplicar un castigo sin escuchar a las partes.",
            "C": "C. Ignorar el conflicto esperando que se resuelva solo aunque escale.",
            "D": "D. Tomar partido de inmediato por el estudiante más conocido."
        },
        "respuesta_correcta": "A",
        "explicacion": "Privilegia la regulación pacífica, la escucha, el debido proceso y la convivencia escolar."
    }
]

(banco_dir / "banco_lengua.json").write_text(
    json.dumps({"area": "Lengua Castellana", "total_items": len(banco_lengua), "preguntas": banco_lengua}, ensure_ascii=False, indent=2),
    encoding="utf-8"
)
(banco_dir / "banco_sociales.json").write_text(
    json.dumps({"area": "Ciencias Sociales", "total_items": len(banco_sociales), "preguntas": banco_sociales}, ensure_ascii=False, indent=2),
    encoding="utf-8"
)

def construir_sesiones(carpeta_destino: Path, banco: list, area_nombre: str, participante_label: str, num_sesiones: int = 10, preg_por_sesion: int = 10):
    for s_idx in range(1, num_sesiones + 1):
        cod = f"sesion-{s_idx:02d}"
        s_dir = carpeta_destino / cod
        s_dir.mkdir(parents=True, exist_ok=True)

        # Tomar preguntas de forma aleatoria sin repetir en la misma sesión
        pool = [dict(x) for x in banco]
        random.shuffle(pool)
        elegidas = pool[:preg_por_sesion]

        preguntas_out = []
        md_out = [f"# Explicaciones — {cod.upper()} ({area_nombre} · {participante_label})\n"]

        for idx_p, p in enumerate(elegidas, start=1):
            item = dict(p)
            item["numero"] = idx_p
            item["id"] = f"{p['id']}-{cod.upper()}"
            item["area"] = area_nombre
            item["opciones"] = ["A", "B", "C", "D"]
            preguntas_out.append(item)

            md_out.append(f"## {idx_p}. {item['id']}")
            md_out.append(f"- **Eje:** {item['eje']}")
            md_out.append(f"- **Respuesta correcta:** {item['respuesta_correcta']}")
            md_out.append(f"- **Por qué es la {item['respuesta_correcta']}:** {item['explicacion']}\n")

        obj_sesion = {
            "sesion": cod,
            "titulo": f"Sesión {s_idx:02d} · {area_nombre}",
            "area": area_nombre,
            "participante": participante_label,
            "total_preguntas": len(preguntas_out),
            "preguntas": preguntas_out
        }

        (s_dir / "preguntas.json").write_text(
            json.dumps(obj_sesion, ensure_ascii=False, indent=2),
            encoding="utf-8"
        )
        (s_dir / "explicaciones.md").write_text("\n".join(md_out), encoding="utf-8")

construir_sesiones(lengua_dir, banco_lengua, "Lengua Castellana", "LuzD-León (p1)", num_sesiones=10, preg_por_sesion=10)
construir_sesiones(sociales_dir, banco_sociales, "Ciencias Sociales", "Edwarm (p2)", num_sesiones=10, preg_por_sesion=10)

print(f"Banco creado: {len(banco_lengua)} preguntas Lengua, {len(banco_sociales)} preguntas Sociales. 10 sesiones generadas por área.")
