-- 1. SELECT: agenda completa con paciente, especialista y especialidad
SELECT c.id AS cita_id, p.expediente,
 p.nombres || ' ' || p.apellidos AS paciente,
 e.nombres || ' ' || e.apellidos AS especialista,
 esp.nombre AS especialidad, c.fecha_cita, c.hora_cita, c.estado
FROM citas c
INNER JOIN pacientes p ON c.paciente_id = p.id
INNER JOIN especialistas e ON c.especialista_id = e.id
INNER JOIN especialidades esp ON e.especialidad_id = esp.id
ORDER BY c.fecha_cita, c.hora_cita;

-- 2. SELECT: historial clínico y seguimientos por paciente
SELECT p.expediente, p.nombres || ' ' || p.apellidos AS paciente,
 h.diagnostico, h.tratamiento, s.fecha_control, s.evolucion, s.estado_seguimiento
FROM historial_atencion h
INNER JOIN pacientes p ON h.paciente_id = p.id
LEFT JOIN seguimientos_especialista s ON h.id = s.historial_id;

-- 3. INSERT
INSERT INTO citas (paciente_id, especialista_id, fecha_cita, hora_cita, motivo_consulta, estado)
VALUES (1, 2, '2026-11-26', '14:00:00', 'Evaluación metabólica complementaria', 'PROGRAMADA');

-- 4. UPDATE
UPDATE citas SET estado = 'CONFIRMADA' WHERE id = 4;
UPDATE pacientes SET telefono = '9900-7788' WHERE expediente = 'EXP-2026-0001';

-- 5. DELETE
DELETE FROM citas WHERE paciente_id = 1 AND fecha_cita = '2026-11-26' AND hora_cita = '14:00:00';