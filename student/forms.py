from django import forms
from .models import Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        exclude = ['id', 'enrollment_date']

        widgets = {
            'name': forms.TextInput(attrs={
    'class': 'w-full border border-gray-300 rounded-lg p-2 focus:outline-none focus:ring-2 focus:ring-blue-500'
}),
            'email': forms.EmailInput(attrs={
                'class': 'w-full border rounded-lg p-2',
                'placeholder': 'Email'
            }),
            'age': forms.NumberInput(attrs={
                'class': 'w-full border rounded-lg p-2',
                'placeholder': 'Age'
            }),
            'address': forms.Textarea(attrs={
                'class': 'w-full border rounded-lg p-2',
                'rows': 3,
                'placeholder': 'Address'
            }),
            'phone_number': forms.TextInput(attrs={
                'class': 'w-full border rounded-lg p-2',
                'placeholder': 'Phone Number'
            }),
            'gender': forms.Select(
                choices=[
                    ('Male', 'Male'),
                    ('Female', 'Female'),
                    ('Other', 'Other')
                ],
                attrs={'class': 'w-full border rounded-lg p-2'}
            ),
            'department': forms.TextInput(attrs={
                'class': 'w-full border rounded-lg p-2',
                'placeholder': 'Department'
            }),
            'session': forms.TextInput(attrs={
                'class': 'w-full border rounded-lg p-2',
                'placeholder': 'Session'
            }),
            'profile_picture': forms.ClearableFileInput(attrs={
                'class': 'w-full border rounded-lg p-2'
            }),
        }