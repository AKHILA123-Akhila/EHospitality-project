from django.shortcuts import render, redirect, get_object_or_404
from django.core.paginator import Paginator
from django.forms import modelformset_factory
from .models import User, Facility, Appointment
from .forms import UserForm, AppointmentForm

# -------------------------------
# 📊 Dashboard
# -------------------------------
def dashboard(request):
    try:
        users = User.objects.all()
    except Exception as e:
        users = []
        print("User table error:", e)

    try:
        facilities = Facility.objects.all()
    except Exception as e:
        facilities = []
        print("Facility table error:", e)

    try:
        appointments = Appointment.objects.all()
    except Exception as e:
        appointments = []
        print("Appointment table error:", e)

    return render(request, 'admin_panel/dashboard.html', {
        'users': users,
        'facilities': facilities,
        'appointments': appointments
    })

# -------------------------------
# 👥 User Management
# -------------------------------
def view_users(request):
    user_list = User.objects.all().order_by('username')
    paginator = Paginator(user_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)
    return render(request, 'admin_panel/view_users.html', {'page_obj': page_obj})

def edit_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    form = UserForm(request.POST or None, instance=user)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('view_users')
    return render(request, 'admin_panel/edit_user.html', {'form': form, 'user': user})

def delete_user(request, user_id):
    user = get_object_or_404(User, id=user_id)
    user.delete()
    return redirect('view_users')

def create_users(request):
    UserFormSet = modelformset_factory(User, form=UserForm, extra=5, can_delete=False)
    if request.method == 'POST':
        formset = UserFormSet(request.POST)
        if formset.is_valid():
            formset.save()
            return redirect('view_users')
    else:
        formset = UserFormSet(queryset=User.objects.none())
    return render(request, 'admin_panel/create_users.html', {'formset': formset})

# -------------------------------
# 🏥 Facility Management
# -------------------------------
def manage_facility(request):
    if request.method == 'POST':
        action = request.POST.get('action')

        if action == 'add':
            name = request.POST.get('new_name')
            department = request.POST.get('new_department')
            location = request.POST.get('new_location')

            if name and department and location:
                Facility.objects.create(name=name, department=department, location=location)

        elif action == 'delete':
            ids_to_delete = request.POST.getlist('delete_ids')
            if ids_to_delete:
                Facility.objects.filter(id__in=ids_to_delete).delete()

        return redirect('manage_facility')

    facility_list = Facility.objects.all().order_by('name')
    paginator = Paginator(facility_list, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    return render(request, 'admin_panel/manage_facility.html', {
        'page_obj': page_obj
    })

def edit_facility(request, id):
    facility = get_object_or_404(Facility, id=id)
    if request.method == 'POST':
        facility.name = request.POST['name']
        facility.department = request.POST['department']
        facility.location = request.POST['location']
        facility.save()
        return redirect('manage_facility')
    return render(request, 'admin_panel/edit_facility.html', {'facility': facility})

def view_facility_resources(request, facility_id):
    facility = get_object_or_404(Facility, id=facility_id)
    return render(request, 'admin_panel/view_resources.html', {
        'facility': facility,
        'resources': facility.resources
    })

# -------------------------------
# 📅 Appointment Management
# -------------------------------
def manage_appointments(request):
    appointments = Appointment.objects.all().order_by('-date', '-time')
    paginator = Paginator(appointments, 10)
    page_number = request.GET.get('page')
    page_obj = paginator.get_page(page_number)

    total_appointments = Appointment.objects.count()

    return render(request, 'admin_panel/manage_appointments.html', {
        'page_obj': page_obj,
        'total_appointments': total_appointments
    })

def book_appointment(request):
    form = AppointmentForm(request.POST or None)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('manage_appointment')
    return render(request, 'admin_panel/book_appointment.html', {'form': form})

def edit_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    form = AppointmentForm(request.POST or None, instance=appointment)
    if request.method == 'POST' and form.is_valid():
        form.save()
        return redirect('manage_appointment')
    return render(request, 'admin_panel/edit_appointment.html', {'form': form, 'appointment': appointment})

def delete_appointment(request, appointment_id):
    appointment = get_object_or_404(Appointment, id=appointment_id)
    appointment.delete()
    return redirect('manage_appointment')

# -------------------------------
# 🧑‍⚕️ Doctor Assignment
# -------------------------------
def assign_doctors(request, facility_id):
    facility = get_object_or_404(Facility, id=facility_id)
    doctors = User.objects.filter(role='doctor')
    if request.method == 'POST':
        selected_ids = request.POST.getlist('doctor_ids')
        facility.assigned_doctors.set(selected_ids)
        facility.save()
        return redirect('manage_facility')
    return render(request, 'admin_panel/assign_doctors.html', {
        'facility': facility,
        'doctors': doctors
    })
