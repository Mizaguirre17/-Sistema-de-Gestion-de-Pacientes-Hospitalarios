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
            'fecha_nacimiento': forms.DateInput(attrs={'type': 'date'}),
            'direccion': forms.Textarea(attrs={'rows': 2}),
            'alergias': forms.Textarea(attrs={'rows': 2}),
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
            'motivo_consulta': forms.Textarea(attrs={'rows': 2}),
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
            'diagnostico': forms.Textarea(attrs={'rows': 2}),
            'tratamiento': forms.Textarea(attrs={'rows': 2}),
            'observaciones': forms.Textarea(attrs={'rows': 2}),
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
            'evolucion': forms.Textarea(attrs={'rows': 2}),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'