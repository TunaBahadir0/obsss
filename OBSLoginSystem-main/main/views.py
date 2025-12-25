from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib import messages
from django.views.decorators.csrf import csrf_protect

# --- MOCK (Taklit) Servisler 
def send_mock_email(email):
    
    print(f"--------------------------------------------------")
    print(f"MOCK SERVICE: {email} adresine doğrulama kodu gönderildi: 123456")
    print(f"--------------------------------------------------")
    return True

def send_mock_sms(phone):
    print(f"--------------------------------------------------")
    print(f"MOCK SERVICE: {phone} numarasına SMS kodu gönderildi: 123456")
    print(f"--------------------------------------------------")
    return True

# --- Views ---

# Ana Giriş Ekranı
@csrf_protect
def home(request):
    
    if request.user.is_authenticated:
        return redirect('dashboard')

    if request.method == 'POST':
        kadi = request.POST.get('username')
        sifre = request.POST.get('password')
        
        
        user = authenticate(request, username=kadi, password=sifre)
        
        if user is not None:
            
            login(request, user)
           
            return redirect('dashboard')
        else:
            
            messages.error(request, 'Kullanıcı adı veya parola hatalı!')
            
    return render(request, 'main/home.html')


def dashboard(request):
    if not request.user.is_authenticated:
        return redirect('home')
    return render(request, 'main/dashboard.html')

# Çıkış Yapma (Logout)
def logout_view(request):
    logout(request)
    messages.info(request, "Başarıyla çıkış yapıldı.")
    return redirect('home')

def select_verification(request):
    return render(request, 'main/select_verification.html')

@csrf_protect
def forgot_password_email(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        
        send_mock_email(email)
        messages.success(request, f"{email} adresine kod gönderildi (Kod: 123456)")
        return redirect('verify_email')
    else:
        return render(request, 'main/forgot_password_email.html')

@csrf_protect
def forgot_password_phone(request):
    if request.method == 'POST':
        phone = request.POST.get('phone')
        # Mock servisi çalıştır
        send_mock_sms(phone)
        messages.success(request, f"{phone} numarasına kod gönderildi (Kod: 123456)")
        return redirect('verify_phone')
    else:
        return render(request, 'main/forgot_password_phone.html')

@csrf_protect
def verify_email(request):
    if request.method == 'POST':
        code = request.POST.get('code') 
        # Mock kod kontrolü
        if code == "123456":
            messages.success(request, "E-Mail doğrulama başarılı! Lütfen yeni şifrenizi belirleyin.")
            return redirect('reset_password')
        else:
            messages.error(request, "Hatalı Kod! Lütfen tekrar deneyin.")
    return render(request, 'main/verify_email.html')

@csrf_protect
def verify_phone(request):
    if request.method == 'POST':
        code = request.POST.get('code')
        if code == "123456":
            messages.success(request, "SMS doğrulama başarılı! Lütfen yeni şifrenizi belirleyin.")
            return redirect('reset_password')
        else:
            messages.error(request, "Hatalı Kod!")
    return render(request, 'main/verify_phone.html')

@csrf_protect
def reset_password(request):
    if request.method == 'POST':
        p1 = request.POST.get('password')
        p2 = request.POST.get('rpassword')
        
        if p1 == p2 and p1:
            
            messages.success(request, "Şifreniz başarıyla değiştirildi! Giriş yapabilirsiniz.")
            return redirect('home')
        else:
            messages.error(request, "Şifreler eşleşmiyor!")
            
    return render(request, 'main/reset_password.html')