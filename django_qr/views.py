from django.shortcuts import render
from .forms import QRCodeForm
import qrcode
import os 
from django.conf import settings

def generate_qr_code(request):
    if request.method =='POST':
        form = QRCodeForm(request.POST)
        if form.is_valid():
            res_name = form.cleaned_data['restaurant_name']
            url = form.cleaned_data['url']
            
            #Generate QR Code ->make is inbuilt func of qrcode library
            qr = qrcode.make(url)
            file_name = res_name.replace(" ","_").lower() + '_menu.png'
            file_path = os.path.join(settings.MEDIA_ROOT, file_name) #/media/prerna_restaurant_menu.png (media ke folder se ayega img kyuki django mai directly nahi kar sakte hai img access allow nahi karta django so thats why hume media conf(configuaration karna padta hai folder bana ke))
            qr.save(file_path)

            #print('file_path==>',file_path) #file_path url and media url path is diff


            #Create Image URL
            qr_url = os.path.join(settings.MEDIA_URL,file_name)
            #print('media url==>',qr_url)  #media path media folder ke png img se ayega

            context ={
                'res_name': res_name,
                'qr_url': qr_url,
                'file_name' : file_name,

            }
            return render(request,'qr_result.html',context)
        


    #Jab user pehli baar page open karega. Usne submit nahi kiya. matlab ye GET Request hai
    else:
        form = QRCodeForm()  #ye ek empty form bana raha hai Abhi koi data nahi hai.sirf blank form hai
        #Python se HTML ko data bhejna.
        context = {
            'form' : form,
        }
        return render(request,'generate_qr_code.html',context)  #generate_qr_code.html kholo aur uske andar context bhi bhejo.

