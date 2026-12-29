"""Agenda mensal com o limite de 20 posts do Metricool grátis.
Uso: python3 agenda.py AAAA-MM        lista os dias de post do mês
     python3 agenda.py AAAA-MM-DD     diz se nesse dia tem post, horário, tipo e saldo do mês"""
import sys, csv, os
from datetime import date, timedelta as td
LIMITE = 20
FORCA = {2: 5, 4: 4, 3: 3, 0: 2, 1: 1}   # qua, sex, qui, seg, ter: do melhor ao mais fraco às 9h
def pascoa(y):
    a, b, c = y % 19, y // 100, y % 100; d, e = divmod(b, 4); g = (8*b+13)//25; h = (19*a+b-d-g+15) % 30
    i, k = divmod(c, 4); l = (32+2*e+2*i-h-k) % 7; m = (a+11*h+22*l)//451
    n = h+l-7*m+114; return date(y, n//31, n % 31+1)
def domingo(y, m, n): p = date(y, m, 1); return p + td((6-p.weekday()) % 7 + 7*(n-1))
def datas(y):
    p = pascoa(y)
    return {p-td(47): 'Carnaval', date(y,2,17): 'Dia Mundial do Gato', date(y,3,8): 'Dia da Mulher', p: 'Páscoa', date(y,4,21): 'Tiradentes',
        date(y,5,1): 'Dia do Trabalho', domingo(y,5,2): 'Dia das Mães', p+td(60): 'Corpus Christi (BH)', date(y,6,12): 'Dia dos Namorados', date(y,6,24): 'São João',
        domingo(y,8,2): 'Dia dos Pais', date(y,8,15): 'Assunção de N. Sra. (BH)', date(y,9,7): 'Independência', date(y,10,4): 'Dia dos Animais',
        date(y,10,12): 'Dia das Crianças e N. Sra. Aparecida', date(y,11,20): 'Consciência Negra', date(y,12,12): 'Aniversário de BH', date(y,12,25): 'Natal', date(y,12,31): 'Virada de ano'}
CICLO = ['cão', 'gato', 'cão', 'gato', 'variado']
def mes(y, m):
    dias = []; d = date(y, m, 1)
    while d.month == m: dias.append(d); d += td(1)
    esp = {k: v for k, v in datas(y).items() if k.month == m}
    # 1º de janeiro fica livre: o Ano-Novo já é tratado em 31/12
    uteis = [d for d in dias if d.weekday() < 5 and d not in esp and (d.month, d.day) != (1, 1)]
    sobra = len(uteis) + len(esp) - LIMITE
    cortar = sorted(uteis, key=lambda d: (FORCA[d.weekday()], -d.day))[:max(0, sobra)]
    esc = sorted([d for d in uteis if d not in cortar] + list(esp)); out = []; i = 0
    for d in esc:
        if d in esp: out.append((d, '09:00', 'data: ' + esp[d]))
        else: out.append((d, '09:00', CICLO[i % 5])); i += 1
    return out
def agenda(y, m):
    # dezembro/2026: arranque, usa o saldo que restava do mês
    if (y, m) == (2026, 12): return [(date(2026,12,29),'18:00','gato'),(date(2026,12,30),'09:00','cão'),(date(2026,12,30),'15:00','cão'),(date(2026,12,31),'09:00','data: Ano-Novo'),(date(2026,12,31),'15:00','variado')]
    return mes(y, m)
def usados(y, m):
    f = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'historico.csv')
    return sum(r['data'].startswith(f'{y}-{m:02d}') for r in csv.DictReader(open(f)))
if __name__ == '__main__':
    p = [int(x) for x in sys.argv[1].split('-')]; a = agenda(p[0], p[1]); S = ['seg','ter','qua','qui','sex','sáb','dom']
    if len(p) == 3:
        alvo = [x for x in a if x[0] == date(*p)]
        print('\n'.join(f'POSTAR {d} ({S[d.weekday()]}) {h} {t}' for d, h, t in alvo) or 'SEM POST nesse dia')
    else: print('\n'.join(f'{d} {S[d.weekday()]} {h} {t}' for d, h, t in a)); print('total', len(a))
    print(f'Usados no mês: {usados(p[0], p[1])} de {LIMITE}')
