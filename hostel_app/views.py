from django.shortcuts import render, redirect
from django.contrib import messages
from .models import User, FoodRequest, HostelAdmin, MessAdmin


# ---------------- MULTI SIGNUP PAGE ----------------
def multi_signup(request):
    if request.method == "POST":

        # ---------------- STUDENT SIGNUP ----------------
        if "student_id" in request.POST:
            name = request.POST.get("name")
            student_id = request.POST.get("student_id")
            password = request.POST.get("password")

            if User.objects.filter(student_id=student_id).exists():
                return render(request, "multi_signup.html", {
                    "tab": "student",
                    "error": "Student already registered!"
                })

            User.objects.create(
                name=name,
                student_id=student_id,
                password=password
            )

            request.session["student_id"] = student_id
            return redirect("dashboard")

        # ---------------- HOSTEL ADMIN SIGNUP ----------------
        elif "hostel_username" in request.POST:
            if HostelAdmin.objects.exists():
                messages.error(request, "Hostel admin already registered. Please login.")
                return redirect("hostel_admin_login")

            name = request.POST.get("name")
            username = request.POST.get("hostel_username")
            password = request.POST.get("password")

            HostelAdmin.objects.create(
                name=name,
                username=username,
                password=password
            )

            request.session["hostel_admin"] = username
            return redirect("hostel_admin_dashboard")

        # ---------------- MESS ADMIN SIGNUP ----------------
        elif "mess_username" in request.POST:
            if MessAdmin.objects.exists():
                messages.error(request, "Mess admin already registered. Please login.")
                return redirect("mess_admin_login")

            name = request.POST.get("name")
            username = request.POST.get("mess_username")
            password = request.POST.get("password")

            MessAdmin.objects.create(
                name=name,
                username=username,
                password=password
            )

            request.session["mess_admin"] = username
            return redirect("mess_admin_dashboard")

    return render(request, "multi_signup.html", {"tab": "student"})


# ---------------- STUDENT LOGIN ----------------
def login_page(request):
    if request.method == "POST":
        student_id = request.POST.get("student_id")
        password = request.POST.get("password")

        user = User.objects.filter(student_id=student_id, password=password).first()

        if user:
            request.session["student_id"] = student_id
            return redirect("dashboard")

        return render(request, "login.html", {"error": "Invalid credentials!"})

    return render(request, "login.html")


# ---------------- STUDENT PAGES ----------------
def dashboard(request):
    if "student_id" not in request.session:
        return redirect("login")
    return render(request, "dashboard.html")


def history(request):
    if "student_id" not in request.session:
        return redirect("login")
    return render(request, "history.html")


def qr_page(request):
    student_id = request.session.get("student_id")
    user = User.objects.filter(student_id=student_id).first()
    return render(request, "qr.html", {"user": user})


def request_page(request):
    if request.method == "POST":
        student_id = request.POST.get("student_id")

        try:
            student = User.objects.get(student_id=student_id)
        except:
            return render(request, "request.html", {"error": "Student ID not found!"})

        FoodRequest.objects.create(
            student=student,
            hostel=request.POST.get("hostel"),
            room=request.POST.get("room"),
            meal=request.POST.get("meal"),
            urgency=request.POST.get("urgency"),
            delivery_method=request.POST.get("delivery"),
            symptoms=request.POST.get("symptoms"),
            status="Pending Hostel Approval"
        )

        messages.success(request, "Food request submitted successfully!")
        return redirect("dashboard")

    return render(request, "request.html")


# ---------------- HOSTEL ADMIN LOGIN ----------------
def hostel_admin_login(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        admin = HostelAdmin.objects.filter(username=username, password=password).first()

        if admin:
            request.session["hostel_admin"] = username
            return redirect("hostel_admin_dashboard")

        return render(request, "hostel_admin_login.html", {"error": "Invalid Credentials"})

    return render(request, "hostel_admin_login.html")


# ---------------- HOSTEL ADMIN DASHBOARD ----------------
def hostel_admin_dashboard(request):
    if "hostel_admin" not in request.session:
        return redirect("hostel_admin_login")

    requests = FoodRequest.objects.filter(status="Pending Hostel Approval")
    return render(request, "hostel_admin_dashboard.html", {"requests": requests})


def approve_request(request, id):
    fr = FoodRequest.objects.get(id=id)
    fr.status = "Pending Mess Delivery"
    fr.save()
    return redirect("hostel_admin_dashboard")


def reject_request(request, id):
    fr = FoodRequest.objects.get(id=id)
    fr.status = "Rejected"
    fr.save()
    return redirect("hostel_admin_dashboard")


# ---------------- QR SCAN ----------------
def scan_qr_page(request):
    return render(request, "scan_qr.html")


def process_student(request, student_id):
    try:
        user = User.objects.get(student_id=student_id)
        return render(request, "student_details.html", {"user": user})

    except User.DoesNotExist:
        return render(request, "student_details.html", {"error": "Student not found!"})


# ---------------- MESS ADMIN LOGIN ----------------
def mess_admin_login(request):
    if request.method == "POST":
        username = request.POST.get("mess_username")   # FIXED ✔
        password = request.POST.get("password")

        admin = MessAdmin.objects.filter(username=username, password=password).first()

        if admin:
            request.session["mess_admin"] = username
            return redirect("mess_admin_dashboard")

        return render(request, "mess_admin_login.html", {"error": "Invalid Credentials"})

    return render(request, "mess_admin_login.html")


# ---------------- MESS ADMIN DASHBOARD ----------------
def mess_admin_dashboard(request):
    if "mess_admin" not in request.session:
        return redirect("mess_admin_login")

    requests = FoodRequest.objects.filter(status="Pending Mess Delivery")
    return render(request, "mess_admin_dashboard.html", {"requests": requests})


def mess_admin(request):
    if "mess_admin" not in request.session:
        return redirect("mess_admin_login")
    return redirect("mess_admin_dashboard")


def update_request_status(request, id):
    fr = FoodRequest.objects.get(id=id)
    fr.status = request.POST.get("status")
    fr.save()
    return redirect("mess_admin_dashboard")


def circular_page(request):
    return render(request, "circular.html")
