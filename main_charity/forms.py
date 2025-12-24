from django import forms
from .models import HelpOffer
from .models import RequestHelp
from .models import News

class HelpOfferForm(forms.ModelForm):
    class Meta:
        model = HelpOffer
        fields = ['title', 'description', 'contact_info']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Наприклад: Одяг для дітей', 'class': 'form-control'}),
            'description': forms.Textarea(attrs={'placeholder': 'Опишіть, яку допомогу ви хочете надати', 'rows': 4, 'class': 'form-control'}),
            'contact_info': forms.TextInput(attrs={'placeholder': 'Телефон, email або соцмережі', 'class': 'form-control'}),
        }

class RequestHelpForm(forms.ModelForm):
    class Meta:
        model = RequestHelp
        fields = ['title', 'description']
        widgets = {
            'title': forms.TextInput(attrs={'placeholder': 'Назва запиту'}),
            'description': forms.Textarea(attrs={'rows': 4, 'placeholder': 'Опишіть, яку допомогу вам потрібно'}),
        }


class NewsForm(forms.ModelForm):
    class Meta:
        model = News
        fields = ['title', 'text', 'image']