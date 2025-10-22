from django import forms


class CreateProjectForm(forms.Form):
    title = forms.CharField(max_length=100)
        
class CreateNewTask(forms.Form):
    title = forms.CharField(max_length=100)
    description = forms.CharField(widget=forms.Textarea)
