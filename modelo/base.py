"""Peças prontas para as artes da Tops Rações (1080x1350). Veja exemplo.py."""
import os, subprocess, sys
AQUI = os.path.dirname(os.path.abspath(__file__))
u = lambda p: 'file://' + os.path.join(AQUI, p)
_P = '<ellipse cx="20" cy="45" rx="10" ry="14"/><ellipse cx="39" cy="24" rx="11" ry="15"/><ellipse cx="62" cy="24" rx="11" ry="15"/><ellipse cx="81" cy="45" rx="10" ry="14"/><path d="M50 45c-14 0-28 22-28 33 0 14 16 11 28 11s28 3 28-11c0-11-14-33-28-33z"/>'
CSS = f'''<!DOCTYPE html><meta charset=utf-8><style>
@font-face{{font-family:Kau;src:url({u('fontes/kaushan.woff2')})}}@font-face{{font-family:BC;font-weight:800;src:url({u('fontes/barlow800.woff2')})}}@font-face{{font-family:BC;font-weight:600;src:url({u('fontes/barlow600.woff2')})}}
*{{box-sizing:border-box;margin:0}}body{{width:1080px;height:1350px;position:relative;overflow:hidden}}.a{{position:absolute}}
.k{{font-family:Kau;line-height:1.12}}.b{{font-family:BC;font-weight:800;line-height:1}}.m{{font-family:BC;font-weight:600;line-height:1.15}}</style>'''
def corpo(fundo, conteudo): return f'{CSS}<body style="background:{fundo}">{conteudo}'
def logo(x, y, w=215): return f'<img class=a src="{u("logo.png")}" style="left:{x}px;top:{y}px;width:{w}px;border-radius:50%;filter:drop-shadow(0 8px 12px #0005)">'
def pata(x, y, w, giro, cor): return f'<svg class=a viewBox="0 0 100 100" style="left:{x}px;top:{y}px;width:{w}px;transform:rotate({giro}deg)"><g fill="{cor}">{_P}</g></svg>'
def pacote(arq, estilo): return f'<img class=a src="{u("pacotes/"+arq)}" style="filter:drop-shadow(0 22px 18px #0006);{estilo}">'
def foto_fundo_branco(arq, estilo): return f'<img class=a src="{u("fotos/"+arq)}" style="mix-blend-mode:multiply;-webkit-mask-image:linear-gradient(#0000 0,#000 13%,#000 87%,#0000),linear-gradient(90deg,#0000,#000 10%,#000 80%,#0000);-webkit-mask-composite:source-in;{estilo}">'
def foto(arq, estilo='left:0;top:0;width:1080px'):
    """Foto cheia, sem multiply (fundos escuros ou coloridos). Aceita mask no estilo para sumir na cor do fundo."""
    return f'<img class=a src="{u("fotos/"+arq)}" style="{estilo}">'
def veu(css): return f'<div class=a style="inset:0;background:{css}"></div>'
def titulo(x, y, cor, l1, l2, cor2, t1=84, t2=112, extra=''): return f'<div class=a style="left:{x}px;top:{y}px;color:{cor};{extra}"><div class=b style="font-size:{t1}px">{l1}</div><div class=k style="font-size:{t2}px;color:{cor2}">{l2}</div></div>'
def marca_dagua(cor, pos, op=.5):
    """Patinhas de marca d'água para espaços vazios. pos = [(x, y, largura, giro), ...]. Coloque ANTES das fotos/pacotes ou só em área vazia."""
    return f'<div class=a style="inset:0;opacity:{op}">' + ''.join(pata(x, y, w, g, cor) for x, y, w, g in pos) + '</div>'
def sombra(x, y, w): return f'<div class=a style="left:{x}px;top:{y}px;width:{w}px;height:46px;background:radial-gradient(#0007,#0000 68%)"></div>'
def item(cor, txt): return f'<div class=m style="display:flex;align-items:center;gap:18px;margin-bottom:14px;font-size:41px"><svg viewBox="0 0 100 100" width=58 height=58 style="flex:none"><circle cx=50 cy=50 r=50 fill="{cor}"/><g fill="#fff" transform="translate(21 18) scale(.58)">{_P}</g></svg>{txt}</div>'
def selo(estilo, fundo, cor, linha, sabor): return f'<div class="a m" style="{estilo};background:{fundo};color:{cor};border-radius:20px;padding:12px 28px 14px;font-size:32px;box-shadow:0 8px 16px #0004;transform:rotate(-2deg)">{linha}<div class=b style="font-size:46px">{sabor}</div></div>'
_PIN = '<svg width=34 height=44 viewBox="0 0 34 44" style="vertical-align:-8px"><path d="M17 0C7 0 0 7 0 17c0 12 17 27 17 27s17-15 17-27C34 7 27 0 17 0z" fill="currentColor"/><circle cx=17 cy=16 r=6.5 fill="#fff" stroke="#0003"/></svg>'
def rodape(fundo='#fbd53d', cor='#1c1a19', frase='Venha conferir!', fundo2='#1c1a19', cor2='#fbd53d'):
    return f'<div class="a b" style="left:0;right:0;bottom:0;height:104px;display:flex;align-items:center;gap:26px;padding-left:40px;font-size:41px;white-space:nowrap;background:{fundo};color:{cor}"><span>WhatsApp (31) 99174-4242</span><span style="opacity:.5">|</span><span>{_PIN} Rua Iara, 371</span><span class=k style="margin-left:auto;height:100%;display:flex;align-items:center;font-weight:400;font-size:40px;padding:0 34px 0 44px;border-radius:60px 0 0 0;background:{fundo2};color:{cor2}">{frase}</span></div>'
def salvar(html, saida):
    """Gera um JPG 1080x1350."""
    from playwright.sync_api import sync_playwright
    from PIL import Image
    tmp = '/tmp/_arte.html'; open(tmp, 'w').write(html); os.makedirs(os.path.dirname(os.path.abspath(saida)), exist_ok=True)
    exe = next((e for e in ('/usr/bin/google-chrome', '/usr/bin/chromium') if os.path.exists(e)), None)
    with sync_playwright() as pw:
        b = pw.chromium.launch(executable_path=exe, args=['--no-sandbox']); p = b.new_page(viewport=dict(width=1080, height=1350))
        p.goto('file://' + tmp); p.evaluate('document.fonts.ready'); p.wait_for_timeout(500); p.screenshot(path='/tmp/_arte.png'); b.close()
    Image.open('/tmp/_arte.png').convert('RGB').save(saida, quality=93)
