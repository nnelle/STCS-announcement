from django import forms
from . models import Announcement, Comment

class post_form(forms.ModelForm):
    class Meta:
        model = Announcement
        fields = ('title', 'title_tag', 'author', 'body', 'image')

        widgets = {
            'title': forms.TextInput(attrs={'class': 'form-control'}),    
            'title_tag': forms.TextInput(attrs={'class': 'form-control'}),
            'author': forms.Select(attrs={'class': 'form-control'}),
            'body': forms.Textarea(attrs={'class': 'form-control'}),           
        }


class comment_form(forms.ModelForm):
    class Meta:
        model = Comment
        fields = ('name', 'body',)

        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control'}),    
            'body': forms.Textarea(attrs={'class': 'form-control'}),           
        }

