from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from django.db.models import Q
from .models import (
    UsuariosSistema, Pacientes, Especialistas, Especialidades,
    Citas, HistorialAtencion, SeguimientosEspecialista
)
from .forms import PacienteForm, CitaForm, HistorialForm, SeguimientoForm


def login_view(request):
    if request.method == 'POST':
        correo = request.POST.get('correo', '').strip()
        usuario = UsuariosSistema.objects.filter(correo=correo, activo=True).first()
        if usuario:
            request.session['usuario_id'] = usuario.id
            request.session['usuario_nombre'] = usuario.nombre_completo
            request.session['usuario_rol'] = usuario.rol
            return redirect('inicio')
        messages.error(request, 'Correo no encontrado o usuario inactivo.')
    usuarios = UsuariosSistema.objects.filter(activo=True)
    return render(request, 'login.html', {'usuarios': usuarios})


def logout_view(request):
    request.session.flush()
    return redirect('login')


def inicio(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    contexto = {
        'total_pacientes': Pacientes.objects.count(),
        'total_citas': Citas.objects.count(),
        'total_especialistas': Especialistas.objects.count(),
        'total_historiales': HistorialAtencion.objects.count(),
        'ultimas_citas': Citas.objects.select_related('paciente', 'especialista').order_by('-fecha_cita')[:5],
    }
    return render(request, 'inicio.html', contexto)


def lista_pacientes(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    q = request.GET.get('q', '').strip()
    pacientes = Pacientes.objects.all().order_by('-id')
    if q:
        pacientes = pacientes.filter(
            Q(nombres__icontains=q) | Q(apellidos__icontains=q) |
            Q(expediente__icontains=q) | Q(identidad__icontains=q)
        )
    return render(request, 'pacientes_lista.html', {'pacientes': pacientes, 'q': q})


def crear_paciente(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    form = PacienteForm(request.POST or None)
    if form.is_valid():
        try:
            form.save()
            messages.success(request, 'Paciente registrado correctamente en Supabase.')
            return redirect('lista_pacientes')
        except Exception as e:
            messages.error(request, f'Error al guardar: {e}')
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Registrar Nuevo Paciente', 'volver': 'lista_pacientes'})


def editar_paciente(request, pk):
    if 'usuario_id' not in request.session:
        return redirect('login')
    paciente = get_object_or_404(Pacientes, pk=pk)
    form = PacienteForm(request.POST or None, instance=paciente)
    if form.is_valid():
        try:
            form.save()
            messages.success(request, 'Datos del paciente actualizados.')
            return redirect('lista_pacientes')
        except Exception as e:
            messages.error(request, f'Error al actualizar: {e}')
    return render(request, 'formulario.html', {'form': form, 'titulo': f'Editar Paciente: {paciente.nombres}', 'volver': 'lista_pacientes'})


def eliminar_paciente(request, pk):
    if 'usuario_id' not in request.session:
        return redirect('login')
    paciente = get_object_or_404(Pacientes, pk=pk)
    try:
        paciente.delete()
        messages.success(request, 'Paciente eliminado correctamente.')
    except Exception:
        messages.error(request, 'No se puede eliminar este paciente porque tiene citas o historiales asociados.')
    return redirect('lista_pacientes')


def lista_citas(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    citas = Citas.objects.select_related('paciente', 'especialista').order_by('-fecha_cita', 'hora_cita')
    return render(request, 'citas_lista.html', {'citas': citas})


def crear_cita(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    form = CitaForm(request.POST or None)
    if form.is_valid():
        try:
            form.save()
            messages.success(request, 'Cita médica programada correctamente.')
            return redirect('lista_citas')
        except Exception as e:
            messages.error(request, f'No se pudo programar la cita (posible cruce de horario): {e}')
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Programar Nueva Cita', 'volver': 'lista_citas'})


def editar_cita(request, pk):
    if 'usuario_id' not in request.session:
        return redirect('login')
    cita = get_object_or_404(Citas, pk=pk)
    form = CitaForm(request.POST or None, instance=cita)
    if form.is_valid():
        try:
            form.save()
            messages.success(request, 'Cita actualizada.')
            return redirect('lista_citas')
        except Exception as e:
            messages.error(request, f'Error: {e}')
    return render(request, 'formulario.html', {'form': form, 'titulo': f'Editar Cita #{cita.id}', 'volver': 'lista_citas'})


def eliminar_cita(request, pk):
    if 'usuario_id' not in request.session:
        return redirect('login')
    cita = get_object_or_404(Citas, pk=pk)
    try:
        cita.delete()
        messages.success(request, 'Cita eliminada.')
    except Exception:
        messages.error(request, 'No se puede eliminar la cita porque ya tiene un historial clínico registrado.')
    return redirect('lista_citas')


def lista_especialistas(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    especialistas = Especialistas.objects.select_related('especialidad').all()
    especialidades = Especialidades.objects.all()
    return render(request, 'especialistas_lista.html', {'especialistas': especialistas, 'especialidades': especialidades})


def lista_historial(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    historiales = HistorialAtencion.objects.select_related('paciente', 'especialista', 'cita').order_by('-fecha_atencion')
    return render(request, 'historial_lista.html', {'historiales': historiales})


def crear_historial(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    form = HistorialForm(request.POST or None)
    if form.is_valid():
        try:
            form.save()
            messages.success(request, 'Atención clínica registrada.')
            return redirect('lista_historial')
        except Exception as e:
            messages.error(request, f'Error al registrar atención: {e}')
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Registrar Atención Clínica', 'volver': 'lista_historial'})


def lista_seguimientos(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    seguimientos = SeguimientosEspecialista.objects.select_related('historial__paciente', 'especialista').order_by('-fecha_control')
    return render(request, 'seguimientos_lista.html', {'seguimientos': seguimientos})


def crear_seguimiento(request):
    if 'usuario_id' not in request.session:
        return redirect('login')
    form = SeguimientoForm(request.POST or None)
    if form.is_valid():
        try:
            form.save()
            messages.success(request, 'Control de seguimiento registrado.')
            return redirect('lista_seguimientos')
        except Exception as e:
            messages.error(request, f'Error: {e}')
    return render(request, 'formulario.html', {'form': form, 'titulo': 'Programar Seguimiento Médico', 'volver': 'lista_seguimientos'})