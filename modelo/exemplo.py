from base import *
A, V = '#d9671b', '#3f7f66'
salvar(corpo('linear-gradient(160deg,#fbf6ee,#f1e3d1)',
    foto_fundo_branco('cao-creme-fundo-branco.jpg', 'left:-120px;top:230px;width:800px')
    + f'<div class=a style="left:56px;top:56px;color:#3d2a1c"><div class=b style="font-size:88px">Tamanho P.</div><div class=k style="font-size:116px;color:{A}">Fome GG.</div></div>'
    + logo(815, 48) + sombra(590, 1185, 440) + pacote('foster-up-caes-adultos-rp-frango.png', 'right:46px;bottom:150px;height:700px')
    + f'<div class=a style="left:56px;top:318px;color:#3d2a1c">{item(A, "Super premium")}{item(V, "Cães adultos de raças pequenas")}</div>'
    + selo('left:44px;bottom:134px', V, '#fff', 'Foster UP sabor', 'FRANGO E BATATA-DOCE') + pata(690, 345, 90, 20, '#e8d5bd') + rodape()), '/tmp/exemplo.jpg')
