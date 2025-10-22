from django import forms
from app.models import Proyecto

class ProyectoForm(forms.ModelForm):
    class Meta:
        model = Proyecto
        fields = "__all__"
        widgets = {
            # Como clave pondremos el nombre del atributo del modelo, al que queremos personalizar su
            # forma de mostrarse en HTML con las herramientas de Form.
            "fechaInicio": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "fechaTermino": forms.DateInput(attrs={
                "class": "form-control",
                "type": "date"
            }),
            "nombre": forms.TextInput(attrs={"class": "form-control"}),
            "responsable": forms.TextInput(attrs={"class": "form-control"}),
            "prioridad": forms.NumberInput(attrs={
                "class": "form-control", "min": 1, "max": 5}),
        }
        labels = {
            "fechaInicio": "Fecha de Inicio",
            "fechaTermino": "Fecha de Término",
            "nombre": "Nombre del Proyecto",
            "responsable": "Responsable del Proyect",
            "prioridad": "Prioridad (1-5)",
        }
        help_texts = {
            "prioridad": "1 = Baja, 5 = Crítica"
        }
    
    # Aquí estoy fuera de la class Meta, pero dentro del ModelForm
    # OJO!! Hay que respetar el nombre de la función (la nomenclatura). Debe ser clean_atributo
    def clean_nombre(self):
        nombre = self.cleaned_data.get("nombre")
        if len(nombre) < 5:
            raise forms.ValidationError("El nombre del proyecto debe tener al menos 5 caracteres")
        
        return nombre