from django import forms
from captcha.fields import CaptchaField

from .models import Post, Comment


class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        exclude = ('author',)
        widgets = {'post': forms.Textarea(),
                   'pub_date': forms.
                   DateTimeInput(attrs={'type': 'datetime-local'})}


class CommentForm(forms.ModelForm):
    captcha = CaptchaField()

    class Meta:
        model = Comment
        fields = ('text', 'author', 'captcha')
