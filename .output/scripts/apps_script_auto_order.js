/**
 * Auto-ordenamiento dinámico para la hoja 'Trabajos'
 * Se ejecuta automáticamente con cada edición en la planilla (onEdit).
 */
function onEdit(e) {
  var sheet = e ? e.range.getSheet() : SpreadsheetApp.getActiveSpreadsheet().getActiveSheet();
  if (sheet.getName() !== "Trabajos") return;

  var editedRow = e ? e.range.getRow() : 2;
  if (editedRow < 2) return; // Ignorar fila de encabezados

  ordenarTrabajos(sheet);
}

function ordenarTrabajos(sheet) {
  if (!sheet) {
    sheet = SpreadsheetApp.getActiveSpreadsheet().getSheetByName("Trabajos");
  }
  var lastRow = sheet.getLastRow();
  if (lastRow < 2) return;

  var range = sheet.getRange(2, 1, lastRow - 1, 7);
  var values = range.getValues();
  var notes = range.getNotes();

  // Mapeos de prioridad y estado
  var prioWeight = {
    "Urgente": 0,
    "Alta": 1,
    "Normal": 2,
    "Baja": 3
  };

  var items = [];
  for (var i = 0; i < values.length; i++) {
    var rowVals = values[i];
    var noteVal = notes[i][6]; // Columna G (Descripción)

    var cliente = rowVals[0];
    var dev = rowVals[1];
    var titulo = rowVals[2];
    var estado = rowVals[3];
    var prioridad = rowVals[4] || "Normal";
    var deadlineRaw = rowVals[5];
    var descripcion = rowVals[6];

    // Ignorar filas totalmente vacías
    if (!cliente && !titulo && !estado) continue;

    // Clasificación de grupo:
    // 0 = Activos (Pendiente, En curso)
    // 1 = Pausado
    // 2 = Finalizado, Cancelado
    var group = 2;
    if (estado === "Pendiente" || estado === "En curso") {
      group = 0;
    } else if (estado === "Pausado") {
      group = 1;
    }

    // Parsear fecha de deadline
    var dlTime = null;
    if (deadlineRaw instanceof Date && !isNaN(deadlineRaw)) {
      dlTime = deadlineRaw.getTime();
    } else if (typeof deadlineRaw === "string" && deadlineRaw.trim() !== "") {
      var parts = deadlineRaw.trim().split(/[\/\-]/);
      if (parts.length === 3) {
        if (parts[0].length === 4) { // YYYY-MM-DD
          dlTime = new Date(parts[0], parts[1] - 1, parts[2]).getTime();
        } else { // DD/MM/YYYY
          dlTime = new Date(parts[2], parts[1] - 1, parts[0]).getTime();
        }
      }
    }

    items.push({
      values: rowVals,
      note: noteVal,
      group: group,
      prio: prioWeight.hasOwnProperty(prioridad) ? prioWeight[prioridad] : 2,
      estado: estado,
      dlTime: dlTime,
      originalIndex: i
    });
  }

  // Ordenamiento con la jerarquía unificada
  items.sort(function(a, b) {
    // 1. Grupo (Activos -> Pausados -> Finalizados)
    if (a.group !== b.group) return a.group - b.group;

    if (a.group === 0) {
      // Bloque Activos:
      // 1. Prioridad: Urgente > Alta > Normal > Baja
      if (a.prio !== b.prio) return a.prio - b.prio;

      // 2. Con Deadline antes que Sin Deadline
      var aHasDl = a.dlTime !== null ? 0 : 1;
      var bHasDl = b.dlTime !== null ? 0 : 1;
      if (aHasDl !== bHasDl) return aHasDl - bHasDl;

      // 3. Deadline más próximo primero
      if (a.dlTime !== null && b.dlTime !== null && a.dlTime !== b.dlTime) {
        return a.dlTime - b.dlTime;
      }

      // 4. Mismo Deadline: Pendiente antes que En curso
      if (a.dlTime !== null && b.dlTime !== null) {
        var aSt = a.estado === "Pendiente" ? 0 : 1;
        var bSt = b.estado === "Pendiente" ? 0 : 1;
        if (aSt !== bSt) return aSt - bSt;
      }

      // 5. Sin Deadline: En curso antes que Pendiente
      if (a.dlTime === null && b.dlTime === null) {
        var aSt2 = a.estado === "En curso" ? 0 : 1;
        var bSt2 = b.estado === "En curso" ? 0 : 1;
        if (aSt2 !== bSt2) return aSt2 - bSt2;
      }

      return a.originalIndex - b.originalIndex;
    } else {
      // Bloque Pausados y Finalizados:
      // Desempate por deadline más próximo
      var aHasDl2 = a.dlTime !== null ? 0 : 1;
      var bHasDl2 = b.dlTime !== null ? 0 : 1;
      if (aHasDl2 !== bHasDl2) return aHasDl2 - bHasDl2;

      if (a.dlTime !== null && b.dlTime !== null && a.dlTime !== b.dlTime) {
        return a.dlTime - b.dlTime;
      }

      return a.originalIndex - b.originalIndex;
    }
  });

  // Reconstruir matrices de valores y notas
  var newValues = [];
  var newNotes = [];
  for (var j = 0; j < items.length; j++) {
    newValues.push(items[j].values);
    var rowNotes = ["", "", "", "", "", "", items[j].note || ""];
    newNotes.push(rowNotes);
  }

  // Volcado directo
  sheet.getRange(2, 1, newValues.length, 7).setValues(newValues);
  sheet.getRange(2, 1, newNotes.length, 7).setNotes(newNotes);
}

