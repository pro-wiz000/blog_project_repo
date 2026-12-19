
from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.models import User
from django.contrib.auth import authenticate


# class SignupForm(UserCreationForm):

#     email = forms.EmailField(required=True, widget=forms.EmailInput(attrs={
#             'class': 'form-control',
#             'placeholder': 'Enter your email'
#         })
#     )

#     class Meta:
#         model = User

#         fields = [
#             'username',
#             'email',
#             'password1',
#             'password2'
#         ]

        # widgets = {
        #     'username': forms.TextInput(attrs={
        #         'class': 'form-control',
        #         'placeholder': 'Choose a username'
        #     }),
        # }

    # def __init__(self, *args, **kwargs):
    #     super().__init__(*args, **kwargs)

        # for field in self.fields.values():
        #     field.help_text=''


        # self.fields['password1'].widget.attrs.update({
        #     'class': 'form-control',
        #     'placeholder': 'Create a password'
        # })

        # self.fields['password2'].widget.attrs.update({
        #     'class': 'form-control',
        #     'placeholder': 'Confirm your password'
        # })



class SignupForm(UserCreationForm):
    username = None

    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Email address',
        })
    )

    class Meta:
        model = User
        fields = ['email', 'password1', 'password2']

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        for field in self.fields.values():
            field.help_text = ''

        self.fields['password1'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Create password',
        })

        self.fields['password2'].widget.attrs.update({
            'class': 'form-control form-control-lg',
            'placeholder': 'Confirm password',
        })

    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'An account with this email already exists.'
            )

        return email

    def save(self, commit=True):
        user = super().save(commit=False)
        user.email = self.cleaned_data['email']
        user.username = self.cleaned_data['email']

        if commit:
            user.save()

        return user


    def clean_email(self):
        email = self.cleaned_data['email'].strip().lower()

        if User.objects.filter(email__iexact=email).exists():
            raise forms.ValidationError(
                'An account with this email address is already registered!.'
            )

        return email


class EmailLoginForm(forms.Form):
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Email address',
            'autocomplete': 'email',
        })
    )

    password = forms.CharField(
        widget=forms.PasswordInput(attrs={
            'class': 'form-control form-control-lg',
            'placeholder': 'Password',
            'autocomplete': 'current-password',
        })
    )

    def clean(self):
        cleaned_data = super().clean()

        email = cleaned_data.get('email')
        password = cleaned_data.get('password')

        if email and password:
            self.user = authenticate(
                email=email,
                password=password
            )

            if self.user is None:
                raise forms.ValidationError(
                    'Invalid email address or password.'
                )

        return cleaned_data

