"""Artes extras das 15h, 4 a 15/01/2027 (programadas pelo dono no app do Instagram)."""
import sys
from base import *
S='../artes/extras-2027-01/'
S=os.path.join(AQUI,S)
FD='-webkit-mask-image:linear-gradient(90deg,#000 62%,#0000 98%)'
ts='text-shadow:0 3px 14px #0009;'
A={}
A['01-seg-04-golden-gatos-salmao']=corpo('#2b2724', foto('gato-amarelo-olhando-pra-cima.jpg')
 +veu('linear-gradient(#0007,#0000 34%,#0000 60%,#0008)')
 +titulo(56,54,'#fff','Sentiu o cheiro','do salmão?','#ff9a62',86,124,ts)+logo(815,48)
 +pacote('golden-gatos-castrados-salmao.png','right:52px;bottom:138px;height:655px;transform:rotate(3deg)')
 +selo('left:48px;bottom:150px','#ee6a3a','#fff','Golden Gatos Castrados','SABOR SALMÃO')+rodape('#fff','#2b2724','Venha conferir!','#ee6a3a','#fff'))
A['02-ter-05-quatree-supreme-caes']=corpo('linear-gradient(#3a75a6,#28587f)', foto('golden-retriever-fundo-azul.jpg','left:-250px;top:120px;width:1010px;-webkit-mask-image:linear-gradient(90deg,#000 70%,#0000 96%),linear-gradient(#0000,#000 14%);-webkit-mask-composite:source-in')
 +titulo(56,54,'#fff','Cachorro grande,','sorriso maior.','#ffc36b',88,122,ts)+logo(815,48)
 +sombra(600,1180,450)+pacote('quatree-supreme-caes-rmg-frango.png','right:30px;bottom:150px;height:770px')
 +selo('left:44px;bottom:140px','#4a2f22','#fff','Quatree Supreme · raças médias e grandes','FRANGO COM BATATA-DOCE').replace('font-size:46px','font-size:41px').replace('font-size:32px','font-size:28px')+rodape('#fbf3e4','#4a2f22','Venha conferir!','#4a2f22','#ffc36b'))
A['03-qua-06-whiskas-gatos']=corpo('#1a1412', foto('gato-tigrado-closeup.jpg','left:-40px;top:-30px;width:1130px')
 +veu('linear-gradient(#0000 45%,#1a1214e6 78%)')+logo(48,48,200)
 +titulo(56,850,'#fff','Eu vi onde você','guardou a ração.','#f0a4ee',76,86,ts)
 +pacote('whiskas-gatos-adultos-carne.png','right:44px;bottom:140px;height:560px;transform:rotate(4deg)')
 +'<div class="a m" style="left:58px;top:1062px;color:#fff;font-size:42px">Whiskas Carne<br>para gatos adultos</div>'+rodape('#8e1f86','#fff','Venha conferir!','#fff','#8e1f86'))
A['04-qui-07-golden-caes-pequenos']=corpo('linear-gradient(100deg,#bdbcbe,#b4b2b4 60%,#aeacac)', foto('poodle-fundo-cinza.jpg','left:-250px;top:105px;width:1080px;-webkit-mask-image:linear-gradient(90deg,#000 74%,#0000 97%),linear-gradient(#0000,#000 12%);-webkit-mask-composite:source-in')
 +titulo(56,54,'#3a332f','Pose de galã,','fome de verdade.','#c9430f',88,102)+logo(815,48)
 +sombra(610,1180,430)+pacote('golden-caes-rp-frango-arroz.png','right:52px;bottom:150px;height:760px')
 +selo('left:44px;bottom:140px','#2f9c8c','#fff','Golden Formula · porte pequeno','FRANGO, ARROZ E VEGETAIS').replace('font-size:46px','font-size:38px').replace('font-size:32px','font-size:30px')+rodape('#fff','#3a332f','Venha conferir!','#d9500f','#fff'))
A['05-sex-08-coleiras']=corpo('#8fa63a', foto('cao-segurando-guia.jpg','left:0;top:0;width:1080px')
 +veu('linear-gradient(#10240099,#0000 36%,#0000 62%,#0a180099)')
 +titulo(56,46,'#fff','Sextou!','Bora passear?','#ffe04d',90,112,ts)+logo(815,48)
 +'<div class="a" style="left:0;right:0;bottom:104px;height:152px;background:#fffdf4;border-radius:46px 46px 0 0;display:flex;align-items:center;justify-content:center;gap:26px;color:#2f4512"><svg viewBox="0 0 100 100" width=92><g fill="#e2a400">'+__import__('base')._P+'</g></svg><div><div class=b style="font-size:60px">Coleira nova, passeio novo.</div><div class=m style="font-size:38px;margin-top:6px">Escolha a do seu pet na Tops Rações</div></div></div>'
 +rodape('#3f5a17','#fff','Passa aqui!','#ffe04d','#2f4512'))
miau=''.join(f'<div class="a b" style="left:{-40-60*(i%2)}px;top:{250+i*205}px;font-size:250px;letter-spacing:-6px;white-space:nowrap;color:#b9aeee;opacity:.55">MIAU MIAU</div>' for i in range(5))
A['06-seg-11-magnus-cat-castrados']=corpo('linear-gradient(#d9d2fa,#c5baf3)', miau
 +titulo(56,54,'#2a2150','Castrado, sim.','Sem apetite, nunca!','#c81f2d',88,98)+logo(815,1000,220)
 +sombra(250,1175,560)+pacote('magnus-cat-castrados-carne.png','left:235px;bottom:148px;height:850px;transform:rotate(-3deg)')
 +pata(70,1080,120,-18,'#8f7fe0')+pata(840,300,130,20,'#8f7fe0')+pata(60,420,90,-30,'#8f7fe0')
 +rodape('#2a2150','#fff','Venha conferir!','#f59b12','#2a2150'))
A['07-ter-12-premier-ambientes-internos']=corpo('#060809', foto('westie-fundo-preto.jpg','left:-215px;top:130px;width:1080px;'+FD)
 +veu('radial-gradient(circle at 88% 70%,#0d63b588,#0000 52%)')
 +titulo(56,54,'#fff','Dono do sofá.','Fiscal da janela.','#46d3b0',90,108)+logo(815,48)
 +pacote('premier-ambientes-internos-caes-rp-frango-salmao.png','right:48px;bottom:142px;height:770px')
 +selo('left:44px;bottom:140px','#0a9c7c','#fff','Premier Ambientes Internos','FRANGO E SALMÃO')+rodape('#0a58a6','#fff','Venha conferir!','#fff','#0a58a6'))
A['08-qua-13-quatree-life-gatos']=corpo('#efe2d2', foto('gato-maine-coon-creme.jpg','left:-130px;top:125px;width:1080px;-webkit-mask-image:linear-gradient(90deg,#000 76%,#0000 99%),linear-gradient(#0000,#000 20%);-webkit-mask-composite:source-in')
 +veu('linear-gradient(#fbf1e4 6%,#fbf1e400 34%)')
 +titulo(56,50,'#4c3b30','Sua majestade','está servida.','#dd5b45',88,122)+logo(815,48)
 +sombra(590,1180,470)+pacote('quatree-life-gatos-castrados-salmao.png','right:34px;bottom:148px;height:730px')
 +selo('left:44px;bottom:140px','#6c7a4d','#fff','Quatree Life Gatos Castrados','SALMÃO E ARROZ').replace('font-size:32px','font-size:30px')+rodape('#fff','#4c3b30','Venha conferir!','#dd5b45','#fff'))
A['09-qui-14-magnus-todo-dia']=corpo('#0d0c0c', foto('husky-lingua-fundo-preto.jpg','left:-165px;top:150px;width:960px;-webkit-mask-image:linear-gradient(90deg,#000 66%,#0000 98%),linear-gradient(#0000,#000 16%);-webkit-mask-composite:source-in')
 +titulo(56,54,'#fff','Todo dia é dia','dessa alegria!','#ffb01f',90,122)+logo(815,48)
 +veu('radial-gradient(circle at 86% 66%,#f59b1244,#0000 46%)')
 +pacote('magnus-todo-dia-caes-carne.png','right:44px;bottom:140px;height:740px;transform:rotate(2deg)')
 +selo('left:44px;bottom:140px','#d4121d','#fff','Magnus Todo Dia · adultos','SABOR CARNE')+rodape('#ffb01f','#1a1512','Venha conferir!','#d4121d','#fff'))
A['10-sex-15-brinquedos-de-morder']=corpo('#77696a', foto('beagle-mordendo-petisco.jpg','left:-130px;top:-290px;width:1340px')
 +veu('linear-gradient(#0000 55%,#2b2021d9 82%)')+logo(815,48)
 +titulo(56,912,'#fff','Salve o seu chinelo:','dê um mordedor!','#ffc65c',88,126,ts)
 +'<div class="a m" style="left:60px;top:1160px;color:#fff;font-size:42px">Brinquedos de morder na Tops Rações</div>'
 +rodape('#fff','#3b2b26','Passa aqui!','#c4651c','#fff'))
for n,h in A.items():
    if len(sys.argv)<2 or n[:2] in sys.argv[1:]: salvar(h,S+n+'.jpg')
