const PERFILES = {
  p1: { nombre: "LuzD-León", area: "Lengua Castellana", carpeta: "lengua" },
  p2: { nombre: "Edwarm", area: "Ciencias Sociales", carpeta: "sociales" }
};

const ETIQUETAS_EJES = {
  all: "Todos",
  lengua_castellana_disciplinar: "Lengua Castellana",
  ciencias_sociales_disciplinar: "Ciencias Sociales",
  comprension_lectora: "Lectura crítica",
  aptitud_numerica: "Razonamiento cuantitativo",
  pedagogia_normativa: "Pedagogía y normativa",
  psicotecnica_blandas: "Psicotécnica / Blandas"
};

const PLANES_TIEMPO = {
  "1dia": [
    "Revisa citación y anexo técnico: ciudad, hora, documento válido, elementos permitidos/prohibidos y margen de llegada.",
    "Resuelve una sesión completa de 10 preguntas y lee la explicación de cada error sin saltarla.",
    "Practica cálculo mental sin calculadora (porcentajes, proporciones y lectura cuidadosa del enunciado).",
    "Repasa los casos clave de convivencia escolar, inclusión y debido proceso antes de cerrar el día."
  ],
  "1semana": [
    "Completa al menos una sesión diaria alternando tu componente disciplinar con lectura crítica y razonamiento cuantitativo.",
    "Consulta la pestaña de Normativa clave para asociar casos escolares con Ley 115, Decreto 1278, Ley 1620/Decreto 1965, Decreto 1290 y Decreto 1421.",
    "Anota los tipos de error más frecuentes (lectura literal apresurada, sesgo en el enunciado o respuesta extrema en casos).",
    "Revisa el tablero acumulado al final de la semana para focalizar los ejes con menor porcentaje de acierto."
  ],
  "1mes": [
    "Construye constancia diaria con sesiones de 10 preguntas y casos situacionales, registrando cada avance en el tablero.",
    "Profundiza por bloques temáticos en tu área disciplinar (Lengua Castellana o Ciencias Sociales) junto con aptitudes básicas.",
    "Estudia las normas educativas con casos prácticos de aula y convivencia en vez de memorizar artículos aislados.",
    "En la última semana, prioriza repaso de errores, lectura atenta del enunciado y ritmo constante sin calculadora."
  ]
};

const STORAGE_KEY = "simulacro_concurso_estado_v3";
const TEMA_KEY = "simulacro_concurso_tema";
const ENDPOINT_REMOTO = "";

let sesionActual = null;
let explicacionesMdActual = "";
let respuestasUsuario = {};
let ejeFiltroActual = "all";
let timerBaile = null;
let timerLlanto = null;

function leerEstado() {
  const raw = localStorage.getItem(STORAGE_KEY);
  if (raw) {
    try { return JSON.parse(raw); } catch (_) {}
  }
  return {
    sesiones: {},
    acumulado: {
      p1: { aciertos: 0, errores: 0, respondidas: 0 },
      p2: { aciertos: 0, errores: 0, respondidas: 0 }
    }
  };
}

function guardarEstado(estado) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(estado));
}

function aplicarTema(tema) {
  document.documentElement.setAttribute("data-tema", tema);
  localStorage.setItem(TEMA_KEY, tema);
  const btn = document.getElementById("btn-tema");
  if (btn) btn.textContent = tema === "claro" ? "🌑 Modo Negro/Morado" : "☀️ Modo Claro";
}

function actualizarBadgeArea() {
  const sel = document.getElementById("select-participante");
  const badge = document.getElementById("badge-area-activa");
  if (!sel || !badge) return;
  const perfil = PERFILES[sel.value] || PERFILES.p1;
  badge.textContent = "Área: " + perfil.area + " (" + perfil.nombre + ")";
}

function renderizarPlan(clavePlan) {
  const lista = document.getElementById("lista-plan");
  if (!lista) return;
  const pasos = PLANES_TIEMPO[clavePlan] || PLANES_TIEMPO["1dia"];
  document.querySelectorAll(".pill-plan").forEach((b) => {
    b.classList.toggle("activa", b.getAttribute("data-plan") === clavePlan);
  });
  lista.innerHTML = pasos
    .map((txt, idx) => '<li class="paso-item"><span class="paso-num">' + (idx + 1) + '</span><span>' + txt + '</span></li>')
    .join("");
}

function mostrarVista(vistaId) {
  document.querySelectorAll(".vista").forEach((v) => v.classList.remove("activa"));
  document.querySelectorAll(".nav-item[data-vista]").forEach((b) => b.classList.remove("activa"));
  const target = document.getElementById("vista-" + vistaId);
  if (target) target.classList.add("activa");
  document.querySelectorAll('.nav-item[data-vista="' + vistaId + '"]').forEach((b) => b.classList.add("activa"));
  const sidebar = document.getElementById("sidebar");
  if (sidebar) sidebar.classList.remove("abierta");
  if (vistaId === "tablero") renderizarTablero();`n  if (vistaId === "banco") cargarInventarioBanco();
}

function clasificarEje(preg) {
  const raw = String(preg.eje || "").toLowerCase();
  if (raw.includes("social") || raw.includes("hist") || raw.includes("geo") || raw.includes("const") || raw.includes("ciud")) {
    return "ciencias_sociales_disciplinar";
  }
  if (raw.includes("numer") || raw.includes("cuantit")) return "aptitud_numerica";
  if (raw.includes("pedagog") || raw.includes("normat")) return "pedagogia_normativa";
  if (raw.includes("psico") || raw.includes("blanda")) return "psicotecnica_blandas";
  if (raw.includes("lectura")) return "comprension_lectora";
  return "lengua_castellana_disciplinar";
}

function aplicarFiltroEje(eje) {
  ejeFiltroActual = eje;
  document.querySelectorAll(".filtro-eje").forEach((b) => {
    b.classList.toggle("activa", b.getAttribute("data-eje") === eje);
  });
  const badgeEje = document.getElementById("badge-eje-activo");
  if (badgeEje) badgeEje.textContent = "Estamento: " + (ETIQUETAS_EJES[eje] || eje);
  mostrarVista("simulacro");
  if (sesionActual) renderizarPreguntas();
}

function extraerExplicacion(mdText, numero, itemId) {
  const marcador = "## " + numero + ". " + itemId;
  const idx = mdText.indexOf(marcador);
  if (idx === -1) return "Revisa el criterio del estamento y el contexto del caso.";
  const sig = mdText.indexOf("\n## ", idx + marcador.length);
  const bloque = sig !== -1 ? mdText.slice(idx, sig) : mdText.slice(idx);
  const linea = bloque.split("\n").find((l) => l.includes("Por qué es la"));
  return linea ? linea.replace(/^\-\s*/, "").replace(/\*\*/g, "") : bloque.trim();
}

function textoOpcion(preg, letra) {
  if (preg.opciones_detalle && preg.opciones_detalle[letra]) return preg.opciones_detalle[letra];
  return letra + ". Alternativa " + letra;
}

function actualizarProgreso() {
  if (!sesionActual) return;
  const total = sesionActual.preguntas.length;
  const hechas = Object.keys(respuestasUsuario).length;
  const pct = total > 0 ? Math.round((hechas / total) * 100) : 0;
  const cont = document.getElementById("contador-progreso");
  const barra = document.getElementById("barra-fill");
  if (cont) cont.textContent = hechas + " / " + total;
  if (barra) barra.style.width = pct + "%";
}

function activarAnimacionAcierto() {
  const box = document.getElementById("celebracion-baile");
  const msg = document.getElementById("mensaje-baile");
  if (!box) return;
  const frases = [
    "¡Clásico 90s activado! Respuesta correcta.",
    "¡Cha-cha de acierto! Sigue así.",
    "¡Paso firme! Punto sumado al ritmo."
  ];
  if (msg) msg.textContent = frases[Math.floor(Math.random() * frases.length)];
  box.classList.remove("oculto");
  if (timerBaile) clearTimeout(timerBaile);
  timerBaile = setTimeout(() => {
    box.classList.add("oculto");
  }, 2400);
}

function activarAnimacionError() {
  const box = document.getElementById("llanto-error");
  const msg = document.getElementById("mensaje-llanto");
  if (!box) return;
  const frasesErr = [
    "¡Sniff! Esa no era, revisa la explicación.",
    "¡Ay! El bebé llora un poquito, pero tú puedes.",
    "¡A revisar! Lee la pista y sigue avanzando."
  ];
  if (msg) msg.textContent = frasesErr[Math.floor(Math.random() * frasesErr.length)];
  box.classList.remove("oculto");
  if (timerLlanto) clearTimeout(timerLlanto);
  timerLlanto = setTimeout(() => {
    box.classList.add("oculto");
  }, 2400);
}

function actualizarTarjetaPregunta(preg, opElegida) {
  const card = document.querySelector('.pregunta-card[data-qid="' + preg.id + '"]');
  if (!card) return;

  card.querySelectorAll(".opcion-btn").forEach((b) => {
    const opBtn = b.getAttribute("data-op");
    b.classList.remove("ok", "err");
    if (opBtn === opElegida) {
      b.classList.add(opElegida === preg.respuesta_correcta ? "ok" : "err");
    }
  });

  const retro = document.getElementById("retro_" + preg.id);
  if (!retro) return;

  if (opElegida === preg.respuesta_correcta) {
    retro.className = "retro ok";
    retro.innerHTML = "<strong>¡Correcto!</strong> Elegiste <strong>" + opElegida + "</strong>.";
    activarAnimacionAcierto();
  } else {
    const exp = extraerExplicacion(explicacionesMdActual, preg.numero, preg.id);
    retro.className = "retro err";
    retro.innerHTML = "<strong>Incorrecto.</strong> Elegiste <strong>" + opElegida + "</strong>, la correcta es <strong>" + preg.respuesta_correcta + "</strong>.<br/>" + exp;
    activarAnimacionError();
  }
}

function renderizarPreguntas() {
  const lista = document.getElementById("lista-preguntas");
  const pid = document.getElementById("select-participante").value;
  const perfil = PERFILES[pid] || PERFILES.p1;
  lista.innerHTML = "";

  const filtradas = sesionActual.preguntas.filter((p) => {
    if (ejeFiltroActual === "all") return true;
    return clasificarEje(p) === ejeFiltroActual;
  });

  if (!filtradas.length) {
    lista.innerHTML = '<div class="card-panel">No hay preguntas de este estamento en esta sesión. Cambia a "Todos los estamentos" o carga otra sesión.</div>';
    return;
  }

  filtradas.forEach((preg) => {
    const card = document.createElement("article");
    card.className = "pregunta-card";
    card.setAttribute("data-qid", preg.id);

    const letras = (preg.opciones && preg.opciones.length) ? preg.opciones : ["A", "B", "C", "D"];
    const elegida = respuestasUsuario[preg.id] || "";

    const btns = letras.map((op) => {
      let cls = "";
      if (elegida === op) cls = op === preg.respuesta_correcta ? "ok" : "err";
      return '<button type="button" class="opcion-btn ' + cls + '" data-qid="' + preg.id + '" data-op="' + op + '">' + textoOpcion(preg, op) + '</button>';
    }).join("");

    let retro = '<div id="retro_' + preg.id + '"></div>';
    if (elegida) {
      if (elegida === preg.respuesta_correcta) {
        retro = '<div id="retro_' + preg.id + '" class="retro ok"><strong>¡Correcto!</strong> Elegiste <strong>' + elegida + '</strong>.</div>';
      } else {
        const exp = extraerExplicacion(explicacionesMdActual, preg.numero, preg.id);
        retro = '<div id="retro_' + preg.id + '" class="retro err"><strong>Incorrecto.</strong> Elegiste <strong>' + elegida + '</strong>, la correcta es <strong>' + preg.respuesta_correcta + '</strong>.<br/>' + exp + '</div>';
      }
    }

    card.innerHTML =
      '<div class="pregunta-meta">' +
        '<strong>[' + preg.numero + '/' + sesionActual.total_preguntas + '] (' + preg.id + ') · ' + perfil.nombre + ' (' + perfil.area + ')</strong>' +
        '<span class="chip-morado">' + (preg.eje || perfil.area) + '</span>' +
      '</div>' +
      '<p class="enunciado">' + preg.enunciado + '</p>' +
      '<div class="opciones-col">' + btns + '</div>' +
      retro;

    lista.appendChild(card);
  });

  actualizarProgreso();
}

async function cargarSesion() {
  const pid = document.getElementById("select-participante").value;
  const perfil = PERFILES[pid] || PERFILES.p1;
  const sesionCod = document.getElementById("select-sesion").value;
  actualizarBadgeArea();
  respuestasUsuario = {};

  const lista = document.getElementById("lista-preguntas");
  lista.innerHTML = '<div class="card-panel">Cargando ' + sesionCod + ' de ' + perfil.area + ' para ' + perfil.nombre + '...</div>';

  try {
    const stamp = Date.now();
    const [rPreg, rExp] = await Promise.all([
      fetch("../sesiones/" + perfil.carpeta + "/" + sesionCod + "/preguntas.json?v=" + stamp),
      fetch("../sesiones/" + perfil.carpeta + "/" + sesionCod + "/explicaciones.md?v=" + stamp)
    ]);
    if (!rPreg.ok) throw new Error("No se encontró " + perfil.carpeta + "/" + sesionCod + "/preguntas.json");
    const rawSes = await rPreg.json();
    rawSes.preguntas = barajarLista(rawSes.preguntas || []).map((p, i) => ({ ...p, numero: i + 1 }));
    sesionActual = rawSes;
    explicacionesMdActual = rExp.ok ? await rExp.text() : "";
  } catch (err) {
    lista.innerHTML = '<div class="card-panel retro err">Error al cargar: ' + err.message + '</div>';
    return;
  }

  document.getElementById("panel-progreso").classList.remove("oculto");
  document.getElementById("panel-cierre").classList.remove("oculto");
  document.getElementById("resultado-sesion").classList.add("oculto");
  document.getElementById("titulo-sesion").textContent = sesionActual.titulo || (sesionCod + " · " + perfil.area);
  document.getElementById("subtitulo-sesion").textContent = "Concursante: " + perfil.nombre + " · Área: " + perfil.area;

  renderizarPreguntas();
}

async function guardarYsumarAvance() {
  if (!sesionActual) return;
  const pid = document.getElementById("select-participante").value;
  const perfil = PERFILES[pid] || PERFILES.p1;
  const sesionCod = document.getElementById("select-sesion").value;
  const claveSesion = perfil.carpeta + "_" + sesionCod;

  let aciertos = 0;
  let errores = 0;
  const total = sesionActual.preguntas.length;

  sesionActual.preguntas.forEach((preg) => {
    if (respuestasUsuario[preg.id] === preg.respuesta_correcta) aciertos += 1;
    else errores += 1;
  });

  const estado = leerEstado();
  estado.sesiones[claveSesion] = estado.sesiones[claveSesion] || {};
  const prev = estado.sesiones[claveSesion][pid] || { aciertos: 0, errores: 0, respondidas: 0 };

  estado.acumulado[pid].aciertos += aciertos - prev.aciertos;
  estado.acumulado[pid].errores += errores - prev.errores;
  estado.acumulado[pid].respondidas += total - prev.respondidas;

  estado.sesiones[claveSesion][pid] = {
    sesion: sesionCod,
    area: perfil.area,
    aciertos,
    errores,
    respondidas: total,
    fecha: new Date().toLocaleString("es-CO")
  };

  guardarEstado(estado);
  renderizarTablero();

  let msgRemoto = "Guardado en este navegador.";
  if (ENDPOINT_REMOTO) {
    try {
      await fetch(ENDPOINT_REMOTO, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sesion: sesionCod,
          area: perfil.area,
          participante_id: pid,
          participante_nombre: perfil.nombre,
          aciertos,
          errores,
          total,
          acumulado: estado.acumulado[pid]
        })
      });
      msgRemoto = "Sincronizado en línea.";
    } catch (_) {
      msgRemoto = "Guardado local.";
    }
  }

  const box = document.getElementById("resultado-sesion");
  box.classList.remove("oculto");
  box.textContent = perfil.nombre + " (" + perfil.area + ") en " + sesionCod + ": " + aciertos + "/" + total + " aciertos (" + Math.round((aciertos / total) * 100) + "%). " + msgRemoto;
}

function renderizarTablero() {
  const estado = leerEstado();
  const p1Pts = estado.acumulado.p1?.aciertos ?? 0;
  const p2Pts = estado.acumulado.p2?.aciertos ?? 0;

  const sp1 = document.getElementById("side-p1");
  const sp2 = document.getElementById("side-p2");
  const pill = document.getElementById("pill-resumen");
  if (sp1) sp1.textContent = p1Pts + " pts";
  if (sp2) sp2.textContent = p2Pts + " pts";
  if (pill) pill.textContent = "LuzD-León: " + p1Pts + " · Edwarm: " + p2Pts;

  ["p1", "p2"].forEach((pid) => {
    const card = document.getElementById("card-" + pid);
    if (!card) return;
    const perfil = PERFILES[pid];
    const acc = estado.acumulado[pid] || { aciertos: 0, errores: 0, respondidas: 0 };
    const pct = acc.respondidas > 0 ? ((acc.aciertos / acc.respondidas) * 100).toFixed(1) : "0.0";
    card.innerHTML =
      "<h3>" + perfil.nombre + " · " + perfil.area + "</h3>" +
      '<div class="puntaje-num">' + acc.aciertos + " pts</div>" +
      '<p class="texto-muted">' + acc.respondidas + " respondidas · " + acc.errores + " errores · " + pct + "% acierto</p>" +
      '<div class="barra-track" style="margin-top:0.65rem;"><div class="barra-fill" style="width:' + pct + '%;"></div></div>';
  });

  const tabla = document.getElementById("tabla-historial");
  if (!tabla) return;

  const filas = [];
  Object.entries(estado.sesiones).sort().forEach(([clave, regs]) => {
    Object.entries(regs).forEach(([pid, r]) => {
      const perfil = PERFILES[pid] || { nombre: pid, area: "-" };
      const pct = r.respondidas > 0 ? Math.round((r.aciertos / r.respondidas) * 100) : 0;
      filas.push(
        "<tr>" +
          "<td><strong>" + (r.sesion || clave) + "</strong></td>" +
          "<td>" + perfil.nombre + "</td>" +
          "<td>" + (r.area || perfil.area) + "</td>" +
          "<td>" + r.aciertos + " / " + r.respondidas + "</td>" +
          "<td>" + pct + "%</td>" +
          "<td>" + (r.fecha || "-") + "</td>" +
        "</tr>"
      );
    });
  });

  tabla.innerHTML = filas.length
    ? "<table><thead><tr><th>Sesión</th><th>Participante</th><th>Área</th><th>Aciertos</th><th>%</th><th>Fecha</th></tr></thead><tbody>" + filas.join("") + "</tbody></table>"
    : '<p class="texto-muted">Aún no hay sesiones guardadas en este navegador.</p>';
}

function exportarJson() {
  const blob = new Blob([JSON.stringify(leerEstado(), null, 2)], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "respaldo-simulacros-concurso.json";
  a.click();
  URL.revokeObjectURL(url);
}

document.addEventListener("DOMContentLoaded", () => {
  document.querySelectorAll(".nav-item[data-vista]").forEach((btn) => {
    btn.addEventListener("click", () => mostrarVista(btn.getAttribute("data-vista")));
  });

  document.querySelectorAll(".filtro-eje").forEach((btn) => {
    btn.addEventListener("click", () => aplicarFiltroEje(btn.getAttribute("data-eje")));
  });

  document.querySelectorAll(".pill-plan").forEach((btn) => {
    btn.addEventListener("click", () => renderizarPlan(btn.getAttribute("data-plan")));
  });

  const selPart = document.getElementById("select-participante");
  if (selPart) {
    selPart.addEventListener("change", () => {
      actualizarBadgeArea();
      const visSim = document.getElementById("vista-simulacro");
      if (visSim && visSim.classList.contains("activa")) cargarSesion();
    });
  }

  const btnTema = document.getElementById("btn-tema");
  if (btnTema) {
    btnTema.addEventListener("click", () => {
      const actual = document.documentElement.getAttribute("data-tema");
      aplicarTema(actual === "claro" ? "morado-negro" : "claro");
    });
  }

  const btnMenu = document.getElementById("btn-menu");
  if (btnMenu) {
    btnMenu.addEventListener("click", () => {
      const sb = document.getElementById("sidebar");
      if (sb) sb.classList.toggle("abierta");
    });
  }

  const btnAcord = document.getElementById("btn-acordeon");
  if (btnAcord) {
    btnAcord.addEventListener("click", () => {
      const body = document.getElementById("contenido-acordeon");
      const icon = document.getElementById("icono-acordeon");
      if (!body) return;
      const abierto = !body.classList.contains("oculto");
      body.classList.toggle("oculto");
      if (icon) icon.textContent = abierto ? "▾" : "▴";
    });
  }

  const btnIrSim = document.getElementById("btn-ir-simulacro");
  if (btnIrSim) {
    btnIrSim.addEventListener("click", () => {
      mostrarVista("simulacro");
      cargarSesion();
    });
  }

  const btnIrNorm = document.getElementById("btn-ir-normativa");
  if (btnIrNorm) {
    btnIrNorm.addEventListener("click", () => mostrarVista("normativa"));
  }

  const btnIrBanco = document.getElementById("btn-ir-banco");
  if (btnIrBanco) {
    btnIrBanco.addEventListener("click", () => {
      mostrarVista("banco");
      cargarInventarioBanco();
    });
  }

  const btnRecBanco = document.getElementById("btn-recargar-banco");
  if (btnRecBanco) btnRecBanco.addEventListener("click", cargarInventarioBanco);

  ["select-area-banco", "select-eje-banco"].forEach((id) => {
    const el = document.getElementById(id);
    if (el) el.addEventListener("change", renderizarListaBanco);
  });

  const inpBus = document.getElementById("input-buscar-banco");
  if (inpBus) inpBus.addEventListener("input", renderizarListaBanco);

  const btnCargar = document.getElementById("btn-cargar");
  if (btnCargar) btnCargar.addEventListener("click", cargarSesion);

  const btnGuardar = document.getElementById("btn-guardar-avance");
  if (btnGuardar) btnGuardar.addEventListener("click", guardarYsumarAvance);

  const btnReiniciar = document.getElementById("btn-reiniciar-sesion");
  if (btnReiniciar) btnReiniciar.addEventListener("click", cargarSesion);

  const btnExportar = document.getElementById("btn-exportar-json");
  if (btnExportar) btnExportar.addEventListener("click", exportarJson);

  const toastBaile = document.getElementById("celebracion-baile");
  if (toastBaile) {
    toastBaile.addEventListener("click", () => toastBaile.classList.add("oculto"));
  }

  const toastLlanto = document.getElementById("llanto-error");
  if (toastLlanto) {
    toastLlanto.addEventListener("click", () => toastLlanto.classList.add("oculto"));
  }

  const listaPreg = document.getElementById("lista-preguntas");
  if (listaPreg) {
    listaPreg.addEventListener("click", (ev) => {
      const btn = ev.target.closest(".opcion-btn");
      if (!btn || !sesionActual) return;
      const qid = btn.getAttribute("data-qid");
      const op = btn.getAttribute("data-op");
      const preg = sesionActual.preguntas.find((p) => p.id === qid);
      if (!preg) return;
      respuestasUsuario[qid] = op;
      actualizarTarjetaPregunta(preg, op);
      actualizarProgreso();
    });
  }

  aplicarTema(localStorage.getItem(TEMA_KEY) || "morado-negro");
  actualizarBadgeArea();
  renderizarPlan("1dia");
  renderizarTablero();
});


function barajarLista(arr) {
  const copia = arr.slice();
  for (let i = copia.length - 1; i > 0; i--) {
    const j = Math.floor(Math.random() * (i + 1));
    const tmp = copia[i];
    copia[i] = copia[j];
    copia[j] = tmp;
  }
  return copia;
}

let itemsBancoCache = [];

async function cargarInventarioBanco() {
  const resumen = document.getElementById("resumen-banco");
  const lista = document.getElementById("lista-banco");
  if (!resumen || !lista) return;

  resumen.textContent = "Verificando preguntas en banco_preguntas/...";

  const fuentes = [
    { carpeta: "lengua", areaLabel: "Lengua Castellana", archivo: "../banco_preguntas/banco_lengua.json" },
    { carpeta: "sociales", areaLabel: "Ciencias Sociales", archivo: "../banco_preguntas/banco_sociales.json" }
  ];

  const acum = [];
  const conteos = {};

  for (const f of fuentes) {
    try {
      const res = await fetch(f.archivo + "?v=" + Date.now());
      if (res.ok) {
        const data = await res.json();
        const pregs = Array.isArray(data.preguntas) ? data.preguntas : [];
        conteos[f.carpeta] = pregs.length;
        pregs.forEach((p) => {
          acum.push({
            ...p,
            _carpeta: f.carpeta,
            _areaLabel: p.area || f.areaLabel
          });
        });
      } else {
        conteos[f.carpeta] = 0;
      }
    } catch (_) {
      conteos[f.carpeta] = 0;
    }
  }

  itemsBancoCache = acum;
  const lcCount = conteos.lengua ?? 0;
  const csCount = conteos.sociales ?? 0;
  resumen.textContent =
    "Total en banco: " + acum.length + " preguntas (" +
    "Lengua Castellana: " + lcCount + " · Ciencias Sociales: " + csCount + ")";

  renderizarListaBanco();
}

function renderizarListaBanco() {
  const lista = document.getElementById("lista-banco");
  if (!lista) return;

  const areaSel = document.getElementById("select-area-banco")?.value || "todas";
  const ejeSel = document.getElementById("select-eje-banco")?.value || "all";
  const q = (document.getElementById("input-buscar-banco")?.value || "").trim().toLowerCase();

  const filtrados = itemsBancoCache.filter((p) => {
    if (areaSel !== "todas" && p._carpeta !== areaSel) return false;
    if (ejeSel !== "all" && clasificarEje(p) !== ejeSel) return false;
    if (q) {
      const texto = [
        p.id || "",
        p.eje || "",
        p._areaLabel || "",
        p.enunciado || "",
        p.explicacion || "",
        ...Object.values(p.opciones_detalle || {})
      ].join(" ").toLowerCase();
      if (!texto.includes(q)) return false;
    }
    return true;
  });

  if (!filtrados.length) {
    lista.innerHTML = '<div class="card-panel">No hay preguntas que coincidan con el filtro actual.</div>';
    return;
  }

  lista.innerHTML = filtrados.map((p) => {
    const ops = ["A", "B", "C", "D"]
      .map((l) => {
        const marca = l === p.respuesta_correcta ? " ✓" : "";
        return "<li>" + textoOpcion(p, l) + marca + "</li>";
      })
      .join("");

    return (
      '<article class="pregunta-card">' +
        '<div class="pregunta-meta">' +
          '<strong>' + (p.id || "ITEM") + " · " + p._areaLabel + "</strong>" +
          '<span class="chip-morado">' + (p.eje || "general") + "</span>" +
        "</div>" +
        '<p class="enunciado">' + (p.enunciado || "") + "</p>" +
        '<ul class="lista-normas-tips" style="margin-top:0.35rem;">' + ops + "</ul>" +
        (p.explicacion ? '<p class="texto-muted" style="margin-top:0.65rem;"><strong>Clave (' + (p.respuesta_correcta || "-") + "):</strong> " + p.explicacion + "</p>" : "") +
      "</article>"
    );
  }).join("");
}