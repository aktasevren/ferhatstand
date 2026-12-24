import base64,glob,os
d=os.path.dirname(os.path.abspath(__file__))
f=glob.glob(d+'/../WhatsApp*.jpeg')[0]
s=open(d+'/kaynak.html').read().replace('@@PHOTO@@','data:image/jpeg;base64,'+base64.b64encode(open(f,'rb').read()).decode())
open(d+'/index.html','w').write(s)
