from django import forms
from .models import Pacientes, Citas, HistorialAtencion, SeguimientosEspecialista


class PacienteForm(forms.ModelForm):
    class Meta:
        model = Pacientes
        fields = [
            'expediente', 'identidad', 'nombres', 'apellidos',
            'fecha_nacimiento', 'sexo', 'tipo_sangre',
            'telefono', 'correo', 'direccion', 'alergias'
        ]
        widgets = {
            'expediente': forms.TextInput(attrs={'placeholder': 'Ej: EXP-2026-001'}),
            'identidad': forms.TextInput(attrs={'placeholder': 'Ej: 0801-2004-12345'}),
            'nombres': forms.TextInput(attrs={'placeholder': 'Ej: María Fernanda'}),
            'apellidos': forms.TextInput(attrs={'placeholder': 'Ej: López Martínez'}),
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
            'telefono': forms.TextInput(attrs={'placeholder': 'Ej: +504 9876-5432'}),
            'correo': forms.EmailInput(attrs={'placeholder': 'Ej: paciente@correo.com'}),
            'direccion': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Col. Kennedy, Bloque 12, Casa 4, Tegucigalpa'}),
            'alergias': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Penicilina, mariscos o Ninguna conocida'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class CitaForm(forms.ModelForm):
    class Meta:
        model = Citas
        fields = ['paciente', 'especialista', 'fecha_cita', 'hora_cita', 'motivo_consulta', 'estado']
        widgets = {
            'fecha_cita': forms.DateInput(attrs={'type': 'date'}),
            'hora_cita': forms.TimeInput(attrs={'type': 'time'}),
            'motivo_consulta': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Consulta general, dolor abdominal o control de presión arterial'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'


class HistorialForm(forms.ModelForm):
    class Meta:
        model = HistorialAtencion
        fields = ['cita', 'paciente', 'especialista', 'diagnostico', 'tratamiento', 'observaciones', 'requiere_seguimiento']
        widgets = {
            'diagnostico': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Faringitis aguda bacteriana / Hipertensión controlada'}),
            'tratamiento': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Amoxicilina 500mg cada 8 horas por 7 días e hidratación'}),
            'observaciones': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Paciente estable, mantener reposo y evitar bebidas frías'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for name, field in self.fields.items():
            if name != 'requiere_seguimiento':
                field.widget.attrs['class'] = 'form-control'


class SeguimientoForm(forms.ModelForm):
    class Meta:
        model = SeguimientosEspecialista
        fields = ['historial', 'especialista', 'fecha_control', 'evolucion', 'estado_seguimiento']
        widgets = {
            'fecha_control': forms.DateInput(attrs={'type': 'date'}),
            'evolucion': forms.Textarea(attrs={'rows': 2, 'placeholder': 'Ej: Mejoría notable de síntomas, signos vitales dentro de parámetros normales'}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'