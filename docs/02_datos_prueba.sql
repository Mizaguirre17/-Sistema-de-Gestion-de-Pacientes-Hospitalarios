-- Datos de prueba FICTICIOS
INSERT INTO usuarios_sistema (nombre_completo, correo, password_hash, rol) VALUES
('Admin Hospitalario', 'admin@hospitalprueba.hn', 'pbkdf2_sha256$demo_hash_admin', 'ADMIN'),
('Laura Méndez', 'recepcion@hospitalprueba.hn', 'pbkdf2_sha256$demo_hash_recep', 'RECEPCION'),
('Dr. Carlos Mendoza', 'cmendoza@hospitalprueba.hn', 'pbkdf2_sha256$demo_hash_doc1', 'ESPECIALISTA'),
('Dra. Sofía Castellanos', 'scastellanos@hospitalprueba.hn', 'pbkdf2_sha256$demo_hash_doc2', 'ESPECIALISTA'),
('Dr. Roberto Pineda', 'rpineda@hospitalprueba.hn', 'pbkdf2_sha256$demo_hash_doc3', 'ESPECIALISTA');

INSERT INTO especialidades (nombre, descripcion) VALUES
('Cardiología', 'Diagnóstico y tratamiento de enfermedades del corazón y sistema circulatorio.'),
('Medicina Interna', 'Atención integral de adultos y control de enfermedades crónicas.'),
('Pediatría', 'Atención médica preventiva y curativa para niños y adolescentes.'),
('Dermatología', 'Tratamiento de afecciones de la piel, cabello y uñas.');

INSERT INTO especialistas (usuario_id, especialidad_id, numero_colegiado, nombres, apellidos, telefono, consultorio) VALUES
(3, 1, 'CMH-10452', 'Carlos Alberto', 'Mendoza Rivas', '9988-1122', 'Consultorio 101 - Ala Norte'),
(4, 2, 'CMH-11890', 'Sofía Elena', 'Castellanos Cruz', '9988-3344', 'Consultorio 105 - Ala Norte'),
(5, 3, 'CMH-12304', 'Roberto José', 'Pineda Valladares', '9988-5566', 'Consultorio 202 - Ala Sur');

INSERT INTO pacientes (expediente, identidad, nombres, apellidos, fecha_nacimiento, sexo, tipo_sangre, telefono, correo, direccion, alergias) VALUES
('EXP-2026-0001', '0801-1985-04512', 'Marco Antonio', 'Zelaya Torres', '1985-04-12', 'M', 'O+', '9812-4501', 'mzelaya.prueba@correo.com', 'Col. Kennedy, Bloque 12, Tegucigalpa', 'Penicilina'),
('EXP-2026-0002', '0801-1992-08934', 'Valeria Nicolle', 'Ordoñez Mejía', '1992-09-23', 'F', 'A+', '9745-6120', 'vordonez.prueba@correo.com', 'Res. El Trapiche, Calle Principal, Tegucigalpa', 'Ninguna conocida'),
('EXP-2026-0003', '0801-2018-01298', 'Mateo Alejandro', 'Gálvez Paz', '2018-02-14', 'M', 'O-', '9630-8874', 'familia.galvez@correo.com', 'Col. Miraflores, Sector 3, Tegucigalpa', 'Ibuprofeno'),
('EXP-2026-0004', '0801-1970-03321', 'Rosa Emilia', 'Bautista Flores', '1970-11-05', 'F', 'B+', '9511-2290', 'rbautista.prueba@correo.com', 'Barrio La Granja, Tegucigalpa', 'Sulfas');

INSERT INTO citas (paciente_id, especialista_id, fecha_cita, hora_cita, motivo_consulta, estado) VALUES
(1, 1, '2026-11-24', '09:00:00', 'Chequeo de presión arterial y dolor leve en el pecho', 'ATENDIDA'),
(2, 2, '2026-11-24', '10:30:00', 'Control general y resultados de laboratorio', 'ATENDIDA'),
(3, 3, '2026-11-25', '08:30:00', 'Control pediátrico de crecimiento y vacunación', 'CONFIRMADA'),
(4, 1, '2026-11-25', '11:00:00', 'Evaluación cardiológica preoperatoria', 'PROGRAMADA');

INSERT INTO historial_atencion (cita_id, paciente_id, especialista_id, diagnostico, tratamiento, observaciones, requiere_seguimiento) VALUES
(1, 1, 1, 'Hipertensión arterial estadio 1 controlada', 'Losartán 50 mg cada 24 horas y dieta baja en sodio', 'Paciente estable, monitoreo diario de presión por 15 días.', TRUE),
(2, 2, 2, 'Anemia ferropénica leve', 'Sulfato ferroso 300 mg diario con vitamina C por 60 días', 'Repetir hemograma completo en 1 mes.', TRUE);

INSERT INTO seguimientos_especialista (historial_id, especialista_id, fecha_control, evolucion, estado_seguimiento) VALUES
(1, 1, '2026-12-09', 'Control quincenal de presión arterial y tolerancia al medicamento.', 'PENDIENTE'),
(2, 2, '2026-12-24', 'Revisión de nuevo hemograma y nivel de ferritina.', 'PENDIENTE');