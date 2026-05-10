from django import forms


class NewConversationForm(forms.Form):
    subject = forms.CharField(max_length=255, min_length=3)
    content = forms.CharField(min_length=5, max_length=10000)


class ReplyForm(forms.Form):
    content = forms.CharField(min_length=1, max_length=10000)
