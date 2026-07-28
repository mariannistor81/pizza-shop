from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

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
