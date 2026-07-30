from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.core.mail import send_mail
from django.conf import settings
from .forms import RegisterForm, LoginForm
from .models import PasswordResetOTP


# ── Register View ──
def register_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            username = form.cleaned_data.get('username')
            messages.success(request, f'Account created for {username}! Please login.')
            return redirect('users:login')
        else:
            messages.error(request, 'Please fix the errors below.')
    else:
        form = RegisterForm()
    return render(request, 'users/register.html', {'form': form})


# ── Login View ──
def login_view(request):
    if request.user.is_authenticated:
        return redirect('/')
    if request.method == 'POST':
        form = LoginForm(request.POST)
        if form.is_valid():
            username = form.cleaned_data.get('username')
            password = form.cleaned_data.get('password')
            user = authenticate(request, username=username, password=password)
            if user is not None:
                login(request, user)
                messages.success(request, f'Welcome back, {username}!')
                if user.is_superuser:
                    return redirect('/admin/')
                elif user.is_staff:
                    return redirect('/dashboard/')
                else:
                    return redirect('/')
            else:
                messages.error(request, 'Wrong username or password!')
    else:
        form = LoginForm()
    return render(request, 'users/login.html', {'form': form})


# ── Logout View ──
def logout_view(request):
    logout(request)
    messages.success(request, 'Logged out successfully!')
    return redirect('users:login')


# ── Forgot Password — Enter Email ──
def forgot_password_view(request):
    if request.method == 'POST':
        email = request.POST.get('email')

        # ✅ FIXED — handles multiple users with same email
        user = User.objects.filter(email=email).first()

        if not user:
            messages.error(request, '❌ No account found with this email!')
            return render(request, 'users/forgot_password.html')

        # Generate OTP
        otp_code = PasswordResetOTP.generate_otp()

        # Save OTP to database
        PasswordResetOTP.objects.create(
            user=user,
            otp=otp_code
        )

        # Send OTP email
        send_mail(
            subject='🔑 Your CityFix Password Reset Code',
            message=f'''
Hello {user.get_full_name() or user.username}!

Your password reset code is:

━━━━━━━━━━━━━━━━━━
    {otp_code}
━━━━━━━━━━━━━━━━━━

⚠️ This code expires in 10 minutes!

If you did not request this, ignore this email.

CityFix Team 🏙️
            ''',
            from_email=settings.DEFAULT_FROM_EMAIL,
            recipient_list=[email],
            fail_silently=False,
        )

        # Save email in session for next step
        request.session['reset_email'] = email
        messages.success(request, f'✅ OTP code sent to {email}! Check your inbox!')
        return redirect('users:verify_otp')

    return render(request, 'users/forgot_password.html')


# ── Verify OTP ──
def verify_otp_view(request):
    email = request.session.get('reset_email')

    if not email:
        messages.error(request, 'Session expired! Try again.')
        return redirect('users:forgot_password')

    if request.method == 'POST':
        entered_otp = request.POST.get('otp')

        # ✅ FIXED — handles multiple users with same email
        user = User.objects.filter(email=email).first()

        if not user:
            messages.error(request, '❌ Account not found! Try again.')
            return redirect('users:forgot_password')

        try:
            otp_obj = PasswordResetOTP.objects.filter(
                user=user,
                otp=entered_otp,
                is_used=False
            ).latest('created_at')

            if otp_obj.is_valid():
                # OTP is correct!
                otp_obj.is_used = True
                otp_obj.save()
                request.session['otp_verified'] = True
                messages.success(request, '✅ Code verified! Set your new password.')
                return redirect('users:reset_password')
            else:
                messages.error(request, '❌ Code expired! Request a new one.')

        except PasswordResetOTP.DoesNotExist:
            messages.error(request, '❌ Wrong code! Try again.')

    return render(request, 'users/verify_otp.html', {'email': email})


# ── Reset Password ──
def reset_password_view(request):
    email = request.session.get('reset_email')
    verified = request.session.get('otp_verified')

    if not email or not verified:
        messages.error(request, 'Session expired! Try again.')
        return redirect('users:forgot_password')

    if request.method == 'POST':
        password1 = request.POST.get('password1')
        password2 = request.POST.get('password2')

        if password1 != password2:
            messages.error(request, '❌ Passwords do not match!')
            return render(request, 'users/reset_password.html')

        if len(password1) < 8:
            messages.error(request, '❌ Password must be at least 8 characters!')
            return render(request, 'users/reset_password.html')

        # ✅ FIXED — handles multiple users with same email
        user = User.objects.filter(email=email).first()

        if not user:
            messages.error(request, '❌ Account not found! Try again.')
            return redirect('users:forgot_password')

        # Update password
        user.set_password(password1)
        user.save()

        # Clear session
        del request.session['reset_email']
        del request.session['otp_verified']

        messages.success(request, '🎉 Password reset successful! Login with new password.')
        return redirect('users:login')

    return render(request, 'users/reset_password.html')