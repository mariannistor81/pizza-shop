from django import forms
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as BaseUserAdmin
from django.contrib.auth.forms import UserChangeForm as BaseUserChangeForm
from django.contrib.auth.models import User

from .models import Profile


class UserChangeForm(BaseUserChangeForm):
    phone = forms.CharField(label='Telefon', required=False)
    county = forms.CharField(label='Judet', required=False)
    city = forms.CharField(label='Localitate', required=False)
    address = forms.CharField(label='Adresa', required=False, widget=forms.Textarea(attrs={'rows': 2}))

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        if self.instance and self.instance.pk:
            profile, _ = Profile.objects.get_or_create(user=self.instance)
            self.fields['phone'].initial = profile.phone
            self.fields['county'].initial = profile.county
            self.fields['city'].initial = profile.city
            self.fields['address'].initial = profile.address


class UserAdmin(BaseUserAdmin):
    form = UserChangeForm

    def get_fieldsets(self, request, obj=None):
        fieldsets = super().get_fieldsets(request, obj)
        if not obj:
            return fieldsets

        new_fieldsets = []
        for name, options in fieldsets:
            fields = options.get('fields', ())
            if 'first_name' in fields or 'email' in fields:
                options = dict(options)
                options['fields'] = tuple(fields) + ('phone', 'county', 'city', 'address')
            new_fieldsets.append((name, options))
        return new_fieldsets

    def save_model(self, request, obj, form, change):
        super().save_model(request, obj, form, change)
        profile, _ = Profile.objects.get_or_create(user=obj)
        profile.phone = form.cleaned_data.get('phone', '')
        profile.county = form.cleaned_data.get('county', '')
        profile.city = form.cleaned_data.get('city', '')
        profile.address = form.cleaned_data.get('address', '')
        profile.save()


admin.site.unregister(User)
admin.site.register(User, UserAdmin)
