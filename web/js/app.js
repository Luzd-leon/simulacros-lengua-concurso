const NOMBRES = {
  p1: "LuzD-León",
  p2: "Edwarm"
};

const STORAGE_KEY = "simulacro_lengua_estado_v2";
const TEMA_KEY = "simulacro_lengua_tema";
const ENDPOINT_REMOTO = "";

let sesionActual = null;
let explicacionesMdActual = "";
let respuestasUsuario = {};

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
  if (btn) btn.textContent = tema === "oscuro" ? "☀️ Claro" : "🌙 Oscuro";
}

function inicializarTema() {
  const guardado = localStorage.getItem(TEMA_KEY) || "claro";
  aplicarTema(guardado);
  document.getElementById("btn-tema").addEventListener("click", () => {
    const actual = document.documentElement.getAttribute("data-tema");
    aplicarTema(actual === "oscuro" ? "claro" : "oscuro");
  });
}

function inicializarTabs() {
  document.querySelectorAll(".tab-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const vista = btn.getAttribute("data-vista");
      document.querySelectorAll(".tab-btn").forEach((b) => b.classList.remove("activa"));
      document.querySelectorAll(".vista").forEach((v) => v.classList.remove("activa"));
      btn.classList.add("activa");
      document.getElementById(`vista-${vista}`).classList.add("activa");
      if (vista === "tablero") renderizarTablero();
    });
  });
}

function extraerBloquePregunta(mdText, numero, itemId) {
  const marcador = `## ${numero}. ${itemId}`;
  const idx = mdText.indexOf(marcador);
  if (idx === -1) return "";
  const sig = mdText.indexOf("\n## ", idx + marcador.length);
  return sig !== -1 ? mdText.slice(idx, sig) : mdText.slice(idx);
}

function extraerExplicacion(mdText, numero, itemId) {
  const bloque = extraerBloquePregunta(mdText, numero, itemId);
  if (!bloque) return "Revisa el concepto clave del eje en tu material de estudio.";
  const linea = bloque.split("\n").find((l) => l.includes("Por qué es la"));
  return linea ? linea.replace(/^\-\s*/, "").replace(/\*\*/g, "") : bloque.trim();
}

function obtenerTextoOpcion(preg, letra, mdText) {
  if (preg.opciones_detalle && preg.opciones_detalle[letra]) {
    return preg.opciones_detalle[letra];
  }
  const bloque = extraerBloquePregunta(mdText, preg.numero, preg.id);
  const lineaExp = bloque.split("\n").find((l) => l.includes("Por qué es la"));
  const razon = lineaExp
    ? lineaExp.replace(/^.*Por qué es la\s+[A-D]:\*\*\s*/i, "").replace(/\*\*/g, "").trim()
    : `Alternativa ${letra} vinculada con ${preg.eje || "Lengua Castellana"}.`;

  if (letra === preg.respuesta_correcta) {
    return `${letra}. ${razon}`;
  }
  const pistas = {
    A: "Lectura superficial sin atender al propósito discursivo del enunciado.",
    B: "Enfoque parcial que no abarca la relación central planteada.",
    C: "Confusión entre el sentido literal y el valor inferencial o pragmático.",
    D: "Interpretación descontextualizada frente a la situación comunicativa."
  };
  return `${letra}. ${pistas[letra] || "Opción alternativa de análisis."}`;
}

function actualizarBarraProgreso() {
  if (!sesionActual) return;
  const total = sesionActual.preguntas.length;
  const hechas = Object.keys(respuestasUsuario).length;
  const pct = total > 0 ? Math.round((hechas / total) * 100) : 0;
  document.getElementById("contador-progreso").textContent = `${hechas} / ${total}`;
  document.getElementById("barra-relleno").style.width = `${pct}%`;
}

async function cargarSesion() {
  const sesionCod = document.getElementById("select-sesion").value;
  const pid = document.getElementById("select-participante").value;
  respuestasUsuario = {};

  const lista = document.getElementById("lista-preguntas");
  lista.innerHTML = `<div class="panel">Cargando ${sesionCod}...</div>`;

  try {
    const [rPreg, rExp] = await Promise.all([
      fetch(`../sesiones/${sesionCod}/preguntas.json?v=${Date.now()}`),
      fetch(`../sesiones/${sesionCod}/explicaciones.md?v=${Date.now()}`)
    ]);
    if (!rPreg.ok) throw new Error(`No se encontró preguntas.json para ${sesionCod}`);
    sesionActual = await rPreg.json();
    explicacionesMdActual = rExp.ok ? await rExp.text() : "";
  } catch (err) {
    lista.innerHTML = `<div class="panel retro error">Error al cargar la sesión: ${err.message}</div>`;
    return;
  }

  document.getElementById("panel-progreso").classList.remove("oculto");
  document.getElementById("panel-cierre").classList.remove("oculto");
  document.getElementById("resultado-sesion").classList.add("oculto");
  document.getElementById("titulo-sesion").textContent = sesionActual.titulo || sesionCod;
  document.getElementById("subtitulo-sesion").textContent =
    `Participante activo: ${NOMBRES[pid]} (${pid}) · Haz clic en la opción que consideres correcta`;

  lista.innerHTML = "";

  sesionActual.preguntas.forEach((preg) => {
    const card = document.createElement("article");
    card.className = "pregunta-card";

    const letras = (preg.opciones && preg.opciones.length) ? preg.opciones : ["A", "B", "C", "D"];
    const botonesHtml = letras
      .map((op) => {
        const textoOp = obtenerTextoOpcion(preg, op, explicacionesMdActual);
        return `<button type="button" class="opcion-btn" data-qid="${preg.id}" data-op="${op}" style="text-align:left;">${textoOp}</button>`;
      })
      .join("");

    card.innerHTML = `
      <div class="pregunta-meta">
        <strong>Pregunta ${preg.numero} de ${sesionActual.total_preguntas} (${preg.id})</strong>
        <span class="tag-eje">${preg.eje || "Lengua Castellana"}</span>
      </div>
      <p class="enunciado">${preg.enunciado}</p>
      <div class="opciones-grid" style="grid-template-columns: 1fr;">${botonesHtml}</div>
      <div id="retro_${preg.id}"></div>
    `;

    lista.appendChild(card);
  });

  lista.querySelectorAll(".opcion-btn").forEach((btn) => {
    btn.addEventListener("click", () => {
      const qid = btn.getAttribute("data-qid");
      const elegida = btn.getAttribute("data-op");
      const preg = sesionActual.preguntas.find((p) => p.id === qid);
      if (!preg) return;

      respuestasUsuario[qid] = elegida;

      const grupo = btn.parentElement.querySelectorAll(".opcion-btn");
      grupo.forEach((b) => b.classList.remove("seleccionada-ok", "seleccionada-error"));

      const retro = document.getElementById(`retro_${qid}`);
      if (elegida === preg.respuesta_correcta) {
        btn.classList.add("seleccionada-ok");
        retro.className = "retro ok";
        retro.innerHTML = `<strong>¡Correcto!</strong> Elegiste la opción <strong>${elegida}</strong>.`;
      } else {
        btn.classList.add("seleccionada-error");
        const exp = extraerExplicacion(explicacionesMdActual, preg.numero, preg.id);
        retro.className = "retro error";
        retro.innerHTML = `<strong>Incorrecto.</strong> Elegiste <strong>${elegida}</strong>, la correcta es <strong>${preg.respuesta_correcta}</strong>.<br/>${exp}`;
      }

      actualizarBarraProgreso();
    });
  });

  actualizarBarraProgreso();
}

async function guardarYsumarAvance() {
  if (!sesionActual) return;
  const sesionCod = document.getElementById("select-sesion").value;
  const pid = document.getElementById("select-participante").value;

  let aciertos = 0;
  let errores = 0;
  const total = sesionActual.preguntas.length;

  sesionActual.preguntas.forEach((preg) => {
    if (respuestasUsuario[preg.id] === preg.respuesta_correcta) aciertos += 1;
    else errores += 1;
  });

  const estado = leerEstado();
  estado.sesiones[sesionCod] = estado.sesiones[sesionCod] || {};
  const prev = estado.sesiones[sesionCod][pid] || { aciertos: 0, errores: 0, respondidas: 0 };

  estado.acumulado[pid].aciertos += aciertos - prev.aciertos;
  estado.acumulado[pid].errores += errores - prev.errores;
  estado.acumulado[pid].respondidas += total - prev.respondidas;

  estado.sesiones[sesionCod][pid] = {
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
          participante_id: pid,
          participante_nombre: NOMBRES[pid],
          aciertos,
          errores,
          total,
          acumulado: estado.acumulado[pid]
        })
      });
      msgRemoto = "Sincronizado en línea.";
    } catch (_) {
      msgRemoto = "Guardado local; no se pudo sincronizar en línea.";
    }
  }

  const box = document.getElementById("resultado-sesion");
  box.classList.remove("oculto");
  box.textContent = `${NOMBRES[pid]} en ${sesionCod}: ${aciertos}/${total} aciertos (${Math.round((aciertos / total) * 100)}%). ${msgRemoto}`;
}

function renderizarTablero() {
  const estado = leerEstado();

  ["p1", "p2"].forEach((pid) => {
    const acc = estado.acumulado[pid] || { aciertos: 0, errores: 0, respondidas: 0 };
    const pct = acc.respondidas > 0 ? ((acc.aciertos / acc.respondidas) * 100).toFixed(1) : "0.0";
    document.getElementById(`card-${pid}`).innerHTML = `
      <h3>${NOMBRES[pid]} (${pid})</h3>
      <div class="puntaje-grande">${acc.aciertos} pts</div>
      <p class="texto-suave">${acc.respondidas} respondidas · ${acc.errores} errores · ${pct}% acierto</p>
      <div class="barra-fondo" style="margin-top:0.65rem;">
        <div class="barra-relleno" style="width:${pct}%;"></div>
      </div>
    `;
  });

  document.getElementById("pill-resumen").textContent =
    `LuzD-León: ${estado.acumulado.p1.aciertos} · Edwarm: ${estado.acumulado.p2.aciertos}`;

  const filas = [];
  Object.entries(estado.sesiones).sort().forEach(([sesionCod, registros]) => {
    Object.entries(registros).forEach(([pid, r]) => {
      const pct = r.respondidas > 0 ? Math.round((r.aciertos / r.respondidas) * 100) : 0;
      filas.push(`
        <tr>
          <td><strong>${sesionCod}</strong></td>
          <td>${NOMBRES[pid] || pid}</td>
          <td>${r.aciertos} / ${r.respondidas}</td>
          <td>${pct}%</td>
          <td>${r.fecha || "-"}</td>
        </tr>
      `);
    });
  });

  document.getElementById("tabla-historial").innerHTML = filas.length
    ? `<table><thead><tr><th>Sesión</th><th>Participante</th><th>Aciertos</th><th>%</th><th>Fecha</th></tr></thead><tbody>${filas.join("")}</tbody></table>`
    : `<p class="texto-suave">Aún no hay sesiones guardadas en este navegador.</p>`;
}

function exportarRespaldoJson() {
  const data = JSON.stringify(leerEstado(), null, 2);
  const blob = new Blob([data], { type: "application/json" });
  const url = URL.createObjectURL(blob);
  const a = document.createElement("a");
  a.href = url;
  a.download = "respaldo-simulacros-lengua.json";
  a.click();
  URL.revokeObjectURL(url);
}

document.getElementById("btn-cargar").addEventListener("click", cargarSesion);
document.getElementById("btn-guardar-avance").addEventListener("click", guardarYsumarAvance);
document.getElementById("btn-reiniciar-sesion").addEventListener("click", cargarSesion);
document.getElementById("btn-exportar-json").addEventListener("click", exportarRespaldoJson);

inicializarTema();
inicializarTabs();
renderizarTablero();
