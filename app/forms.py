from django import forms
g=[('Male','male'),('Female','female')]
c=[('python','python'),('django','django'),('sql','sql')]

def check_for_a(value):
    if value[0].lower()=='a':
        raise forms.ValidationError('invaild')
def check_for_age(value):
    if value<=18:
        raise forms.ValidationError('invalid')
class studentdjforms(forms.Form):
    stname=forms.CharField(validators=[check_for_a])
    stage=forms.IntegerField(validators=[check_for_age])
    #gender=forms.ChoiceField(choices=g)
    gender=forms.ChoiceField(choices=g,widget=forms.RadioSelect)
    # cource=forms.MultipleChoiceField(choices=c)
    cource=forms.MultipleChoiceField(choices=c,widget=forms.CheckboxSelectMultiple)
    password=forms.CharField(widget=forms.PasswordInput)
    repassword=forms.CharField()
    address=forms.CharField(widget=forms.Textarea(attrs={'cols':10,'rows':2}))
    botcatcher=forms.CharField(widget=forms.HiddenInput,required=False)
    def clean(self):
        pa=self.cleaned_data['password']
        re=self.cleaned_data['repassword']
        if pa!=re:
            raise forms.ValidationError('invalid_password')
    def clean_botcatcher(self):
        bot=self.cleaned_data['botcatcher']
        if len(bot)>0:
            raise forms.ValidationError('bot')

    
    