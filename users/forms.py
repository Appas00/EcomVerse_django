from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User

TW = 'input-ev w-full px-4 py-2.5 border border-gray-200 rounded-xl text-sm transition-all duration-200 placeholder-gray-400'

class RegisterForm(UserCreationForm):
    email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={'class': TW, 'placeholder': 'you@example.com'}))

    class Meta:
        model = User
        fields = ['username', 'email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        placeholders = {'username': 'Choose a username', 'password1': 'Create a password', 'password2': 'Confirm your password'}
        for name, field in self.fields.items():
            field.widget.attrs.setdefault('class', TW)
            if name in placeholders:
                field.widget.attrs['placeholder'] = placeholders[name]
