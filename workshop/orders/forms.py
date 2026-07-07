from django import forms

from .models import Message


class MessageForm(forms.ModelForm):

    class Meta:
        model = Message
        fields = ('contact', 'details')
        
    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)
        print(self.fields)
