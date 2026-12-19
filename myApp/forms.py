from django import forms

class ContactForm(forms.Form):
    name = forms.CharField(
        min_length=3,
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter your full name'})
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={'class': 'form-control', 'placeholder': 'name@example.com'})
    )
    message = forms.CharField(
        min_length=10,
        widget=forms.Textarea(attrs={'class': 'form-control', 'rows': 3, 'placeholder': 'Write at least 10 characters...'})
    )

    # Custom validation example: block spam words
    def clean_message(self):
        data = self.cleaned_data['message']
        if 'spam' in data.lower():
            raise forms.ValidationError("Please avoid using restricted words.")
        return data
