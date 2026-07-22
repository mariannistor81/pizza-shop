from django import forms
from django.contrib.auth.forms import AuthenticationForm, UserCreationForm
from django.contrib.auth.models import User
from django.core.exceptions import ValidationError

from .models import Profile


class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, label='Email')

    class Meta:
        model = User
        fields = ['username', 'email', 'first_name', 'last_name']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        self.fields['first_name'].required = False
        self.fields['last_name'].required = False
        self.fields['username'].label = 'Nume utilizator'
        self.fields['first_name'].label = 'Prenume'
        self.fields['last_name'].label = 'Nume'
        self.fields['password1'].label = 'Parola'
        self.fields['password2'].label = 'Confirma parola'

    def clean_email(self):
        email = self.cleaned_data['email']
        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError('Exista deja un cont cu acest email.')
        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        # Contul ramane inactiv pana cand userul confirma emailul.
        user.is_active = False
        if commit:
            user.save()
        return user


class ProfileForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['first_name', 'last_name', 'email']
        labels = {
            'first_name': 'Prenume',
            'last_name': 'Nume',
            'email': 'Email',
        }


class ProfileDetailsForm(forms.ModelForm):
    class Meta:
        model = Profile
        fields = ['phone', 'county', 'city', 'address']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 2}),
        }


class EmailVerifiedAuthenticationForm(AuthenticationForm):
    """La login, arata un mesaj clar daca acel cont exista dar nu a fost inca confirmat prin email."""

    def clean(self):
        username = self.cleaned_data.get('username')
        password = self.cleaned_data.get('password')

        if username and password:
            try:
                user = User.objects.get(username=username)
            except User.DoesNotExist:
                user = None

            if user and not user.is_active and user.check_password(password):
                raise ValidationError(
                    'Contul tau nu este confirmat inca. Verifica emailul si acceseaza linkul de confirmare '
                    '(sau retrimite emailul de confirmare mai jos).',
                    code='inactive',
                )

        return super().clean()


class ResendVerificationForm(forms.Form):
    email = forms.EmailField(label='Email', required=True)
