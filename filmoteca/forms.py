from django import forms
from .models import Filme

class FilmeForm(forms.ModelForm):
    class Meta:
        model = Filme
        fields = ['nome', 'descricao', 'produtor', 'ano_lancamento']
        widgets = {
            'nome' : forms.TextInput(attrs={'class': 'form-control' }),
            'descricao' : forms.Textarea(attrs={'class': 'form-control' }),
            'produtor' : forms.TextInput(attrs={'class': 'form-control' }),
            'ano_lancamento': forms.TextInput(attrs={'class': 'form-control' }),        
        }