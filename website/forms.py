from django import forms


class ContactForm(forms.Form):
    name = forms.CharField(max_length=255, min_length=2)
    email = forms.EmailField()
    service = forms.ChoiceField(
        required=False,
        choices=[
            ('', 'Select a service...'),
            ('development', 'Development'),
            ('ai', 'Artificial Intelligence'),
            ('release', 'Release Management'),
            ('security', 'Cyber Security'),
            ('consulting', 'Consulting'),
            ('datascience', 'Data Science'),
        ],
    )
    message = forms.CharField(min_length=10, max_length=5000)
