# Tops Rações: regras das postagens diárias no Instagram

Conta: @topsracoes.pet. Metricool: marca 9415298, fuso America/Sao_Paulo.
Limite: **20 posts por mês** (Metricool grátis). Quem decide os dias é `agenda.py`: **1 post por dia útil, às 9h**, com as datas comemorativas sempre garantidas (mesmo no fim de semana). Se o mês passar de 20, saem terças, o dia útil mais fraco.
O tipo segue o ciclo cão, gato, cão, gato, variado (casinha, coleira, mordedor ou Foster). Como são só 20, cada arte precisa valer: capricho antes de quantidade. Nunca passar de 20 no mês.

## Visual
- Arte 1080x1350 com `modelo/base.py` (veja `modelo/exemplo.py`). Emblema redondo sempre inteiro, em um canto.
- **Fundo sempre claro. Nunca fundo preto ou escuro**, nem foto de ambiente escuro, nem faixa escura atrás do texto.
- Se sobrar espaço vazio, use patinhas de marca d'água (`marca_dagua` no base.py), sem cobrir animal, pessoa, pacote ou texto.
- **Foto sempre com paisagem ou cenário de verdade atrás** (pedido do dono em 30/12/2026): parque, praia, montanha, jardim, rua, quintal, com luz de dia. O pet pode estar sozinho ou interagindo com pessoas adultas; alterne as duas ideias. Interior de casa bem iluminado também vale, mas a paisagem vem primeiro.
- **Evite animal recortado, fundo liso, branco ou de estúdio.** Use a foto cheia (`foto` + `veu` no base.py), não `foto_fundo_branco`. Fotos sem cenário em modelo/fotos ficam só como último recurso. O pacote continua recortado, por cima da foto.
- Título não encosta na logo (a logo ocupa x de 815 a 1030).
- O amarelo é só detalhe; as cores principais vêm da embalagem do produto.
- Foto real de cão ou gato em destaque, com o cenário aparecendo, pacote nítido, título com letra grossa + manuscrita, 1 a 4 destaques com ícone, patinhas suaves.
- Rodapé: WhatsApp (31) 99174-4242, Rua Iara, 371, "Venha conferir!".
- Variar cena, cor, posição e piada. Não repetir a mesma composição em dias seguidos. Pode ter mais de um produto.
- Nada de texto por cima do animal, do rosto de pessoas ou do pacote, nem imagem borrada.

## Legenda
- Português, descontraída, 1 a 3 frases, com "Venha conferir" (ou parecido) e emoji de patinhas. **No máximo 5 hashtags.**

## Cuidados
- **Nada da marca Magnus** (pedido do dono em 29/12/2026).
- Só produtos da lista. Sabor, porte e idade precisam bater com o que está escrito na embalagem da imagem.
- Não citar preço, promoção, desconto, estoque ou entrega. Não prometer cura ou efeito na saúde.
- Premier Urinário e Supreme Dermato: só apresentar o produto e escrever "consulte o veterinário".
- Não usar embalagem com foto de pessoa famosa (ex.: Foster Original e Foster Snacks).

## Produtos (RP = raças pequenas, RMG = médias e grandes, S/C = sem corantes)
- Quatree Supreme: cães RMG, cães RP, gato, Dermato, Light, Sênior 7+ RP
- Quatree Life: cães RMG, cães RP, gato
- Quatree Gourmet: cães RMG sem corantes, cães RP, gato
- Quatree Carne
- Quatree Select: gato castrado, RP filhote, RP, RMG
- Hot Dog: RMG sem corantes, RP. Hot Cat: colorida, sem corantes
- Golden: cães RMG, cães RP, gato
- Premier: RP, RP Ambientes, Gato Urinário
- Whiskas gato
- Foster UP: cães RP, gatos castrados
- Casinhas, coleiras e brinquedos de mordida (imagens genéricas, sem marca)

## Datas comemorativas (são o post do dia; as datas com post fixo estão em `agenda.py`)
Nacionais: Ano-Novo 1/1, Carnaval 9/2/2027, Dia da Mulher 8/3, Páscoa 28/3/2027, Tiradentes 21/4, Dia do Trabalho 1/5, Dia das Mães (2º domingo de maio), Dia dos Namorados 12/6, festas juninas, Dia dos Pais (2º domingo de agosto), Independência 7/9, Dia das Crianças e N. Sra. Aparecida 12/10, Consciência Negra 20/11, Natal 25/12.
Belo Horizonte: Corpus Christi 27/5/2027, Assunção de N. Sra. 15/8, aniversário de BH 12/12.
Pets: Dia Mundial do Gato 17/2, Dia dos Animais 4/10.

## Histórico
Registrar cada post em `historico.csv`. Não repetir produto usado nos últimos 10 posts.

## Posts extras das 15h (extras.csv)
- O dono programa essas artes à mão no app do Instagram. NÃO agendar no Metricool e NÃO copiar para historico.csv (que conta o limite de 20/mês).
- Antes de criar o post das 9h, leia extras.csv: não repita produto, foto de animal nem frase que apareça ali até 7 dias antes ou depois.

## Fotos em alta resolução (melhor jeito)
- A fonte é livre: qualquer site achado no Google Imagens ou na busca, não só Unsplash e Petlove (pedido do dono em 30/12/2026). Como é post comercial, a foto de animal ou pessoa precisa ter licença que permita uso comercial (no Google Imagens: Ferramentas > Direitos de uso; confira na página de origem). Sem marca d'água de banco de imagens. Anote o link de origem em modelo/fotos/origem.csv (arquivo,link,licença).
- Pacote: qualquer loja ou o site do fabricante, desde que a embalagem seja a atual e esteja nítida.
- Dica Petlove: na página do produto, ache o endereço da imagem (`/images/products/ID/product/...`) e troque `/product/` por `/hd_no_extent/`. Abra no navegador, capture e recorte.
- Dica Unsplash: abra `https://images.unsplash.com/photo-ID?w=1080&h=1350&fit=crop&q=90` (só fotos grátis) em janela 1400x992 e capture duas metades, [303,0,1097,496] e [303,496,1097,992], com scale 2. Junte as duas.
- Pacote claro (creme/cinza) some no recortar.py: use contorno manual com grabCut. Os pacotes já prontos estão em modelo/pacotes.
- base.py tem `foto`, `veu` e `titulo` para arte com foto cheia; veja modelo/extras_2027_01.py.
