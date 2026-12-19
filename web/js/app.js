const NOMBRES_PARTICIPANTES = {
  p1: "LuzD-León",
  p2: "Edwarm"
};

// Endpoint opcional para persistencia compartida en línea (Google Apps Script / Supabase / API propia)
const ENDPOINT_REMOTO = "";

let sesionActualData = null;
let respuestasSeleccionadas = {};

function leerEstadoLocal() {
  const raw = localStorage.getItem("simulacro_lengua_estado_v1");
  if (raw) return JSON.parse(raw);
  return {
    sesiones: {},
    acumulado: {
      p1: { aciertos: 0, errores: 0, totalRespondidas: 0 },
      p2: { aciertos: 0, errores: 0, totalRespondidas: 0 }
    }
  };
}

function guardarEstadoLocal(estado) {
  localStorage.setItem("simulacro_lengua_estado_v1", JSON.stringify(estado));
}

function extraerExplicacionDeMarkdown(mdText, numero, itemId) {
  const marcador = `## ${numero}. ${itemId}`;
  const idx = mdText.indexOf(marcador);
  if (idx === -1) return "Revisa el concepto clave del eje en tu material de estudio.";
  const siguiente = mdText.indexOf("\n## ", idx + marcador.length);
  const bloque = siguiente !== -1 ? mdText.slice(idx, siguiente) : mdText.slice(idx);
  const linea = bloque.split("\n").find((l) => l.startsWith("- **Por qué es la "));
  return linea ? linea.replace(/^\-\s*/, "") : bloque;
}

async function cargarSesion() {
  const sesionCod = document.getElementById("select-sesion").value;
  const pid = document.getElementById("select-participante").value;
  respuestasSeleccionadas = {};

  const respPreg = await fetch(`../sesiones/${sesionCod}/preguntas.json`);
  const respExp = await fetch(`../sesiones/${sesionCod}/explicaciones.md`);
  sesionActualData = await respPreg.json();
  const expMd = await respExp.text();

  document.getElementById("titulo-sesion").textContent =
    `${sesionActualData.titulo} — Responde: ${NOMBRES_PARTICIPANTES[pid]}`;

  const contenedor = document.getElementById("lista-preguntas");
  contenedor.innerHTML = "";

  sesionActualData.preguntas.forEach((preg) => {
    const card = document.createElement("div");
    card.className = "pregunta-card";

    const optsHtml = preg.opciones
      .map(
        (op) => `
        <label class="opcion-item">
          <input type="radio" name="preg_${preg.id}" value="${op}" data-qid="${preg.id}" />
          <span>${op}</span>
        </label>`
      )
      .join("");

    card.innerHTML = `
      <div><strong>[${preg.numero}/${sesionActualData.total_preguntas}] (${preg.id})</strong> · <em>${preg.eje}</em></div>
      <p>${preg.enunciado}</p>
      <div class="opciones">${optsHtml}</div>
      <div id="retro_${preg.id}"></div>
    `;

    contenedor.appendChild(card);
  });

  contenedor.querySelectorAll('input[type="radio"]').forEach((input) => {
    input.addEventListener("change", (e) => {
      const qid = e.target.getAttribute("data-qid");
      const elegida = e.target.value;
      respuestasSeleccionadas[qid] = elegida;

      const preg = sesionActualData.preguntas.find((p) => p.id === qid);
      const retroDiv = document.getElementById(`retro_${qid}`);

      if (elegida === preg.respuesta_correcta) {
        retroDiv.className = "retro-ok";
        retroDiv.innerHTML = `¡Correcto! Opción <strong>${elegida}</strong>.`;
      } else {
        const explicacion = extraerExplicacionDeMarkdown(expMd, preg.numero, preg.id);
        retroDiv.className = "retro-error";
        retroDiv.innerHTML = `Incorrecto. Elegiste <strong>${elegida}</strong>, la correcta es <strong>${preg.respuesta_correcta}</strong>.<br/>${explicacion}`;
      }
    });
  });

  document.getElementById("btn-guardar-avance").disabled = false;
  document.getElementById("resultado-sesion").textContent = "";
}

async function guardarYsumarAvance() {
  if (!sesionActualData) return;
  const sesionCod = document.getElementById("select-sesion").value;
  const pid = document.getElementById("select-participante").value;
  const preguntas = sesionActualData.preguntas;

  let aciertos = 0;
  let errores = 0;

  preguntas.forEach((preg) => {
    const dada = respuestasSeleccionadas[preg.id];
    if (dada === preg.respuesta_correcta) aciertos += 1;
    else errores += 1;
  });

  const estado = leerEstadoLocal();
  estado.sesiones[sesionCod] = estado.sesiones[sesionCod] || {};
  const anterior = estado.sesiones[sesionCod][pid] || { aciertos: 0, errores: 0, totalRespondidas: 0 };

  estado.acumulado[pid].aciertos += aciertos - anterior.aciertos;
  estado.acumulado[pid].errores += errores - anterior.errores;
  estado.acumulado[pid].totalRespondidas += preguntas.length - anterior.totalRespondidas;

  estado.sesiones[sesionCod][pid] = {
    aciertos,
    errores,
    totalRespondidas: preguntas.length,
    fecha: new Date().toISOString()
  };

  guardarEstadoLocal(estado);
  renderizarSumatoria();

  let mensajeRemoto = "Guardado localmente en el navegador.";
  if (ENDPOINT_REMOTO) {
    try {
      await fetch(ENDPOINT_REMOTO, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({
          sesion: sesionCod,
          participante_id: pid,
          participante_nombre: NOMBRES_PARTICIPANTES[pid],
          aciertos,
          errores,
          total: preguntas.length,
          acumulado: estado.acumulado[pid]
        })
      });
      mensajeRemoto = "Sincronizado también con el registro en línea.";
    } catch (err) {
      mensajeRemoto = "Guardado local; revisa la conexión con el endpoint en línea.";
    }
  }

  document.getElementById("resultado-sesion").textContent =
    `${NOMBRES_PARTICIPANTES[pid]} en ${sesionCod}: ${aciertos}/${preguntas.length} aciertos. ${mensajeRemoto}`;
}

function renderizarSumatoria() {
  const estado = leerEstadoLocal();
  const filas = Object.entries(NOMBRES_PARTICIPANTES)
    .map(([pid, nombre]) => {
      const acc = estado.acumulado[pid] || { aciertos: 0, errores: 0, totalRespondidas: 0 };
      const pct = acc.totalRespondidas > 0 ? ((acc.aciertos / acc.totalRespondidas) * 100).toFixed(1) : "0.0";
      return `
        <tr>
          <td>${nombre} (${pid})</td>
          <td>${acc.aciertos}</td>
          <td>${acc.errores}</td>
          <td>${acc.totalRespondidas}</td>
          <td>${pct}%</td>
        </tr>`;
    })
    .join("");

  document.getElementById("tabla-sumatoria").innerHTML = `
    <table>
      <thead>
        <tr>
          <th>Participante</th>
          <th>Aciertos acumulados</th>
          <th>Errores acumulados</th>
          <th>Preguntas respondidas</th>
          <th>% Acierto</th>
        </tr>
      </thead>
      <tbody>${filas}</tbody>
    </table>`;

  const p1Acc = estado.acumulado.p1?.aciertos ?? 0;
  const p2Acc = estado.acumulado.p2?.aciertos ?? 0;
  document.getElementById("resumen-global").textContent =
    `LuzD-León: ${p1Acc} pts · Edwarm: ${p2Acc} pts`;
}

document.getElementById("btn-cargar").addEventListener("click", cargarSesion);
document.getElementById("btn-guardar-avance").addEventListener("click", guardarYsumarAvance);
renderizarSumatoria();
