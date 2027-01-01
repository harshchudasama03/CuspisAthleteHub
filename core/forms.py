from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(
        label='Name',
        max_length=100,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your name'}),
        error_messages={'required': 'Please enter your name.'},
    )
    email = forms.EmailField(
        label='Email',
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'you@example.com'}),
        error_messages={
            'required': 'Please enter your email address.',
            'invalid': 'Please enter a valid email address.',
        },
    )
    subject = forms.CharField(
        label='Subject',
        max_length=150,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter subject'}),
        error_messages={'required': 'Please enter a subject.'},
    )
    message = forms.CharField(
        label='Message',
        min_length=10,
        max_length=1000,
        widget=forms.Textarea(
            attrs={'class': 'form-control', 'rows': 4, 'placeholder': 'Write your message'}
        ),
        error_messages={
            'required': 'Please enter a message.',
            'min_length': 'Message must be at least 10 characters long.',
        },
    )

    def full_clean(self):
        super().full_clean()
        for field_name in self.errors:
            if field_name in self.fields:
                existing = self.fields[field_name].widget.attrs.get('class', '')
                if 'is-invalid' not in existing.split():
                    self.fields[field_name].widget.attrs['class'] = f'{existing} is-invalid'.strip()
