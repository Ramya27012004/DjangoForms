from django import forms
g=[('Male','male'),('Female','female')]
c=[('python','python'),('django','django'),('sql','sql')]
class studentdjforms(forms.Form):
    stname=forms.CharField()
    stage=forms.CharField()
    #gender=forms.ChoiceField(choices=g)
    gender=forms.ChoiceField(choices=g,widget=forms.RadioSelect)
    # cource=forms.MultipleChoiceField(choices=c)
    cource=forms.MultipleChoiceField(choices=c,widget=forms.CheckboxSelectMultiple)
    password=forms.CharField(widget=forms.PasswordInput)
    address=forms.CharField(widget=forms.Textarea(attrs={'cols':10,'rows':2}))