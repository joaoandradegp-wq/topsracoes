from base import *
import math,random
random.seed(4)
def fogo(x,y,r,cor): return ''.join(f'<g transform="translate({x} {y}) rotate({i*15})"><path d="M0 {-r*.3} V{-r*.88}" stroke="{cor}" stroke-width="5" stroke-linecap="round"/><circle cy="{-r}" r="6.5" fill="{cor}"/></g>' for i in range(24))
sv='<svg class=a width=1080 height=1350 style="left:0;top:0">'+fogo(905,455,125,'#e58a00')+fogo(715,380,62,'#e23b2c')+'</svg>'
salvar(corpo('linear-gradient(100deg,#8fd0de,#b9e3ec 60%,#cdebf1)', foto('filhote-cinza-fundo-azul-claro.jpg','left:-150px;top:75px;width:890px;filter:brightness(1.12);-webkit-mask-image:linear-gradient(90deg,#000 72%,#0000 98%),linear-gradient(#0000,#000 22%);-webkit-mask-composite:source-in')
 +veu('linear-gradient(#eaf7fa 10%,#eaf7fa00 36%)')+marca_dagua('#fff',[(560,360,75,-14),(50,350,80,-18)],.55)+sv
 +logo(48,48,205)+'<div class="a k" style="left:292px;top:44px;font-size:142px;color:#0f5f86">Feliz 2027!</div>'
 +'<div class="a m" style="left:292px;top:206px;font-size:46px;color:#1f3444">Que não falte cafuné na vida<br>nem ração no pote.</div>'
 +'<div class="a m" style="left:650px;top:612px;width:400px;font-size:34px;color:#1f3444;border-left:6px solid #e0a413;padding-left:20px">Na virada, deixe seu pet em um lugar fechado e tranquilo, longe dos fogos.</div>'
 +sombra(560,1190,500)+pacote('quatree-select-gatos-castrados-carne.png','left:555px;bottom:140px;height:415px')+pacote('quatree-select-caes-adultos-rp-frango.png','left:785px;bottom:140px;height:455px')
 +rodape('#fff','#1f3444','Venha conferir!','#e23b2c','#fff')), os.path.join(AQUI,'../artes/2026-12/arte-4-ano-novo-2027-claro.jpg'))
