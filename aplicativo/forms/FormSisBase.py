#aplicativo\forms\FormSisBase.py
from django import forms
from aplicativo.models.modelSisBase import(
    TabelaSis1, TabelaSis2,
    TabelaSis3, TabelaSis4, TabelaSis5, TabelaSis6,
    TabelaSis7, TabelaSis8, TabelaSis9, TabelaSis10,
    TabelaSis11, TabelaSis12,
    TabelaSis13,
    )

class TabelaSis1Form(forms.ModelForm):
    class Meta:
        model = TabelaSis1
        # Liste apenas os campos que deseja exibir no formulário
        fields = '__all__'
        exclude = ['campo15','campo16']
        campo22 = forms.ModelChoiceField(queryset=TabelaSis2.objects.all())
    
    def form_valid(self, form):
        if form.is_valid():
            print("Formulário válido")
            return super().form_valid(form)
        else:
            print("Formulário inválido")
            print(form.errors)
            return self.form_invalid(form)   

class TabelaSis2Form(forms.ModelForm):
    class Meta:
        model = TabelaSis2
        # Liste apenas os campos que deseja exibir no formulário
        fields = '__all__'
#------
class TabelaSis2Form_b(forms.ModelForm):
    class Meta:
        model = TabelaSis2
        # Liste apenas os campos que deseja exibir no formulário
        fields = '__all__'


# ==========================OneToOneField==========================

class TabelaSis3Form(forms.ModelForm):
    class Meta:
        model = TabelaSis3
        fields = ['Campo1']

class TabelaSis4Form(forms.ModelForm):
    class Meta:
        model = TabelaSis4
        fields = ['Campo1', 'Campo2']
class TabelaSis5Form(forms.ModelForm):
    class Meta:
        model = TabelaSis5
        fields = ['Campo1', 'Campo2']
class TabelaSis6Form(forms.ModelForm):
    class Meta:
        model = TabelaSis6
        fields = ['Campo1', 'Campo2']


#.................................................................................................

#================ OForeignKey(): Um para muitos==========================
class TabelaSis7Form(forms.ModelForm):
    class Meta:
        model = TabelaSis7
        fields = ['Campo1']

class TabelaSis8Form(forms.ModelForm):
    class Meta:
        model = TabelaSis8
        fields = ['Campo1', 'Campo2']

class TabelaSis9Form(forms.ModelForm):
    class Meta:
        model = TabelaSis9
        fields = ['Campo1', 'Campo2']

class TabelaSis10Form(forms.ModelForm):
    class Meta:
        model = TabelaSis10
        fields = ['Campo1', 'Campo2']


#.................................................................................................
#================ ManyToManyField==========================
class TabelaSis11Form(forms.ModelForm):
    class Meta:
        model = TabelaSis11
        fields = ['Campo1']

class TabelaSis12Form(forms.ModelForm):
    class Meta:
        model = TabelaSis12
        fields = ['Campo1', 'Campo2']
        widgets = {
            'Campo2': forms.CheckboxSelectMultiple()  # Exibe checkboxes
            }
#.................................................................................................
#================ ManyToManyField==========================
class TabelaSis11Form(forms.ModelForm):
    class Meta:
        model = TabelaSis11
        fields = ['Campo1']

class TabelaSis12Form(forms.ModelForm):
    class Meta:
        model = TabelaSis12
        fields = ['Campo1', 'Campo2']
        widgets = {
            'Campo2': forms.CheckboxSelectMultiple()  # Exibe checkboxes
            }
#.................................................................................................
#================ ForeignKey('self')==========================
class TabelaSis13Form(forms.ModelForm):
    class Meta:
        model = TabelaSis13
        fields = ['Campo1', 'Campo2']
        widgets = {
            'Campo2': forms.Select(attrs={'class': 'form-control'})
        }
