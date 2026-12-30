"""Post de 31/12/2026 às 15h: casinhas (variado)."""
from base import *
salvar(corpo('#f8f1e6', foto('pessoa-cachorro-casinha-madeira.jpg', 'left:0;top:-238px;width:1080px')
    + veu('linear-gradient(#f8f1e600 64%,#f8f1e6 72%)')
    + marca_dagua('#e6c79c', [(800, 985, 100, 16), (945, 1050, 85, -14), (820, 1130, 80, 10), (960, 1160, 66, 22)], .6)
    + logo(36, 34)
    + titulo(56, 962, '#3b2b20', 'Ano novo,', 'casinha nova!', '#c2601c', 88, 118)
    + '<div class="a m" style="left:60px;top:1182px;color:#3b2b20;font-size:40px">Casinhas para o seu pet na Tops Rações</div>'
    + rodape('#fff', '#3b2b20', 'Venha conferir!', '#c2601c', '#fff')), os.path.join(AQUI, '../artes/2026-12/arte-5-casinha-nova.jpg'))
