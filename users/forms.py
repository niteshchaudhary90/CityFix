from django import forms
from django.contrib.auth.models import User
from django.contrib.auth.forms import UserCreationForm
import re


# ── Register Form ──
class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    last_name = forms.CharField(max_length=50, required=True)

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label

    # ── First Name — only alphabets!
    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not first_name.isalpha():
            raise forms.ValidationError(
                '❌ First name must contain only letters! No numbers or symbols.'
            )
        if len(first_name) < 2:
            raise forms.ValidationError(
                '❌ First name must be at least 2 characters!'
            )
        return first_name.capitalize()

    # ── Last Name — only alphabets!
    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not last_name.isalpha():
            raise forms.ValidationError(
                '❌ Last name must contain only letters! No numbers or symbols.'
            )
        if len(last_name) < 2:
            raise forms.ValidationError(
                '❌ Last name must be at least 2 characters!'
            )
        return last_name.capitalize()

    # ── Username — letters and numbers only, no spaces!
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^[a-zA-Z][a-zA-Z0-9_]{2,}$', username):
            raise forms.ValidationError(
                '❌ Username must start with a letter, be at least 3 characters, '
                'and contain only letters, numbers, or underscores!'
            )
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                '❌ This username is already taken! Choose another.'
            )
        return username.lower()

    # ── Email — proper format!
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                '❌ This email is already registered! Use another email.'
            )
        return email.lower()

    # ── Password — must be strong!
    def clean_password1(self):
        password = self.cleaned_data.get('password1')

        if len(password) < 8:
            raise forms.ValidationError(
                '❌ Password must be at least 8 characters!'
            )
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError(
                '❌ Password must contain at least one UPPERCASE letter! (A-Z)'
            )
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError(
                '❌ Password must contain at least one lowercase letter! (a-z)'
            )
        if not re.search(r'[0-9]', password):
            raise forms.ValidationError(
                '❌ Password must contain at least one number! (0-9)'
            )
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise forms.ValidationError(
                '❌ Password must contain at least one special character! (!@#$%^&*)'
            )
        return password


# ── Login Form ──
class LoginForm(forms.Form):
    username = forms.CharField(max_length=150)
    password = forms.CharField(widget=forms.PasswordInput)

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label


# ── Authority Register Form ──
class AuthorityRegisterForm(UserCreationForm):
    email = forms.EmailField(required=True)
    first_name = forms.CharField(max_length=50, required=True)
    last_name = forms.CharField(max_length=50, required=True)
    department = forms.CharField(max_length=100, required=True)
    secret_code = forms.CharField(max_length=50, required=True)

    class Meta:
        model = User
        fields = [
            'first_name',
            'last_name',
            'username',
            'email',
            'password1',
            'password2',
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        for field in self.fields.values():
            field.widget.attrs['class'] = 'form-control'
            field.widget.attrs['placeholder'] = field.label

    # ── First Name — only alphabets!
    def clean_first_name(self):
        first_name = self.cleaned_data.get('first_name')
        if not first_name.isalpha():
            raise forms.ValidationError(
                '❌ First name must contain only letters!'
            )
        return first_name.capitalize()

    # ── Last Name — only alphabets!
    def clean_last_name(self):
        last_name = self.cleaned_data.get('last_name')
        if not last_name.isalpha():
            raise forms.ValidationError(
                '❌ Last name must contain only letters!'
            )
        return last_name.capitalize()

    # ── Username validation!
    def clean_username(self):
        username = self.cleaned_data.get('username')
        if not re.match(r'^[a-zA-Z][a-zA-Z0-9_]{2,}$', username):
            raise forms.ValidationError(
                '❌ Username must start with a letter and contain only letters, numbers or underscores!'
            )
        if User.objects.filter(username=username).exists():
            raise forms.ValidationError(
                '❌ This username is already taken!'
            )
        return username.lower()

    # ── Email validation!
    def clean_email(self):
        email = self.cleaned_data.get('email')
        if User.objects.filter(email=email).exists():
            raise forms.ValidationError(
                '❌ This email is already registered!'
            )
        return email.lower()

    # ── Strong password!
    def clean_password1(self):
        password = self.cleaned_data.get('password1')
        if len(password) < 8:
            raise forms.ValidationError('❌ Password must be at least 8 characters!')
        if not re.search(r'[A-Z]', password):
            raise forms.ValidationError('❌ Password must have at least one UPPERCASE letter!')
        if not re.search(r'[a-z]', password):
            raise forms.ValidationError('❌ Password must have at least one lowercase letter!')
        if not re.search(r'[0-9]', password):
            raise forms.ValidationError('❌ Password must have at least one number!')
        if not re.search(r'[!@#$%^&*(),.?":{}|<>]', password):
            raise forms.ValidationError('❌ Password must have at least one special character!')
        return password