from django.db import models

class UsuariosSistema(models.Model):
    id = models.BigAutoField(primary_key=True)
    nombre_completo = models.CharField(max_length=120)
    correo = models.CharField(unique=True, max_length=150)
    password_hash = models.CharField(max_length=255)
    rol = models.CharField(max_length=20)
    activo = models.BooleanField(default=True)
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'usuarios_sistema'

    def __str__(self):
        return f"{self.nombre_completo} ({self.rol})"


class Especialidades(models.Model):
    id = models.BigAutoField(primary_key=True)
    nombre = models.CharField(unique=True, max_length=80)
    descripcion = models.TextField(blank=True, null=True)
    activa = models.BooleanField(default=True)

    class Meta:
        managed = False
        db_table = 'especialidades'

    def __str__(self):
        return self.nombre


class Especialistas(models.Model):
    id = models.BigAutoField(primary_key=True)
    usuario = models.OneToOneField(UsuariosSistema, models.DO_NOTHING, blank=True, null=True)
    especialidad = models.ForeignKey(Especialidades, models.DO_NOTHING)
    numero_colegiado = models.CharField(unique=True, max_length=30)
    nombres = models.CharField(max_length=80)
    apellidos = models.CharField(max_length=80)
    telefono = models.CharField(max_length=20)
    consultorio = models.CharField(max_length=30)
    estado = models.CharField(max_length=15, default='ACTIVO')

    class Meta:
        managed = False
        db_table = 'especialistas'

    def __str__(self):
        return f"Dr(a). {self.nombres} {self.apellidos} - {self.especialidad.nombre}"


class Pacientes(models.Model):
    id = models.BigAutoField(primary_key=True)
    expediente = models.CharField(unique=True, max_length=25)
    identidad = models.CharField(unique=True, max_length=20)
    nombres = models.CharField(max_length=80)
    apellidos = models.CharField(max_length=80)
    fecha_nacimiento = models.DateField()
    sexo = models.CharField(max_length=1, choices=[('M', 'Masculino'), ('F', 'Femenino')])
    tipo_sangre = models.CharField(max_length=5, choices=[
        ('O+', 'O+'), ('O-', 'O-'), ('A+', 'A+'), ('A-', 'A-'),
        ('B+', 'B+'), ('B-', 'B-'), ('AB+', 'AB+'), ('AB-', 'AB-')
    ])
    telefono = models.CharField(max_length=20)
    correo = models.CharField(max_length=150, blank=True, null=True)
    direccion = models.TextField()
    alergias = models.TextField(blank=True, null=True, default='Ninguna conocida')
    fecha_registro = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'pacientes'

    def __str__(self):
        return f"{self.expediente} - {self.nombres} {self.apellidos}"


class Citas(models.Model):
    id = models.BigAutoField(primary_key=True)
    paciente = models.ForeignKey(Pacientes, models.DO_NOTHING)
    especialista = models.ForeignKey(Especialistas, models.DO_NOTHING)
    fecha_cita = models.DateField()
    hora_cita = models.TimeField()
    motivo_consulta = models.TextField()
    estado = models.CharField(max_length=20, default='PROGRAMADA', choices=[
        ('PROGRAMADA', 'PROGRAMADA'),
        ('CONFIRMADA', 'CONFIRMADA'),
        ('EN_CURSO', 'EN_CURSO'),
        ('ATENDIDA', 'ATENDIDA'),
        ('CANCELADA', 'CANCELADA'),
        ('NO_ASISTIO', 'NO_ASISTIO'),
    ])
    creado_en = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'citas'

    def __str__(self):
        return f"Cita #{self.id} - {self.paciente.nombres} ({self.fecha_cita})"


class HistorialAtencion(models.Model):
    id = models.BigAutoField(primary_key=True)
    cita = models.OneToOneField(Citas, models.DO_NOTHING)
    paciente = models.ForeignKey(Pacientes, models.DO_NOTHING)
    especialista = models.ForeignKey(Especialistas, models.DO_NOTHING)
    diagnostico = models.TextField()
    tratamiento = models.TextField()
    observaciones = models.TextField(blank=True, null=True)
    requiere_seguimiento = models.BooleanField(default=False)
    fecha_atencion = models.DateTimeField(auto_now_add=True)

    class Meta:
        managed = False
        db_table = 'historial_atencion'


class SeguimientosEspecialista(models.Model):
    id = models.BigAutoField(primary_key=True)
    historial = models.ForeignKey(HistorialAtencion, models.DO_NOTHING)
    especialista = models.ForeignKey(Especialistas, models.DO_NOTHING)
    fecha_control = models.DateField()
    evolucion = models.TextField()
    estado_seguimiento = models.CharField(max_length=20, default='PENDIENTE', choices=[
        ('PENDIENTE', 'PENDIENTE'),
        ('EN_PROGRESO', 'EN_PROGRESO'),
        ('COMPLETADO', 'COMPLETADO'),
    ])

    class Meta:
        managed = False
        db_table = 'seguimientos_especialista'