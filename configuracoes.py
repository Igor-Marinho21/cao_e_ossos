# Configurações compartilhadas. Altere os valores deste arquivo para ajustar o jogo.
# Este projeto usa um item de cada tipo: osso, bola, coleira e comida.

from pathlib import Path

PASTA_PROJETO = Path(__file__).resolve().parent
PASTA_ASSETS = PASTA_PROJETO / "assets"
PASTA_IMAGENS = PASTA_ASSETS / "imagens"
PASTA_SONS = PASTA_ASSETS / "sons"

CAMINHO_IMAGEM_CAO = PASTA_IMAGENS / "cao.png"
CAMINHO_IMAGEM_CAO_ANDANDO = PASTA_IMAGENS / "cao_andando.png"
CAMINHO_IMAGEM_OSSO = PASTA_IMAGENS / "osso.png"
CAMINHO_IMAGEM_BOLA = PASTA_IMAGENS / "bola.png"
CAMINHO_IMAGEM_COLEIRA = PASTA_IMAGENS / "coleira.png"
CAMINHO_IMAGEM_COMIDA = PASTA_IMAGENS / "comida.png"
CAMINHO_IMAGEM_CASINHA = PASTA_IMAGENS / "casinha.png"
CAMINHO_SOM_LATIDO = PASTA_SONS / "latido.mp3"
CAMINHO_SOM_VITORIA = PASTA_SONS / "vitoria.mp3"

# Janela e ritmo do jogo.
TITULO_JANELA = "A Cãoçada de Byte"
LARGURA_TELA = 800
ALTURA_TELA = 600
TAMANHO_TELA = (LARGURA_TELA, ALTURA_TELA)
FPS = 60
ALTURA_PAINEL = 80

# Cores RGB.
COR_FUNDO = (130, 185, 100)
COR_PAINEL = (245, 240, 225)
COR_TEXTO = (35, 35, 35)
COR_VITORIA = (20, 100, 45)

# doguinho: posições dos pixels e velocidade em pixels por segundo.
TAMANHO_CAO = (64, 64)
POSICAO_INICIAL_CAO = (60, 260)
VELOCIDADE_CAO = 240.0

# Os itens, posicionado pelo canto superior esquerdo.
TOTAL_OSSOS = 1
TAMANHO_OSSO = (60, 36)
POSICOES_OSSOS = ((210, 150),)

TOTAL_BOLAS = 1
TAMANHO_BOLA = (48, 48)
POSICOES_BOLAS = ((390, 245),)

TOTAL_COLEIRAS = 1
TAMANHO_COLEIRA = (48, 48)
POSICOES_COLEIRAS = ((540, 150),)

TOTAL_COMIDAS = 1
TAMANHO_COMIDA = (55, 48)
POSICOES_COMIDAS = ((280, 440),)

# Aliases mantidos para compatibilidade com o esqueleto de jogo.py.
TOTAL_BOLINHAS_TENIS = TOTAL_BOLAS
TOTAL_SACOS_RACAO = TOTAL_COMIDAS

# Casinha e região da entrada: x, y, largura e altura.
TAMANHO_CASINHA = (100, 130)
POSICAO_CASINHA = (670, 390)
AREA_ENTRADA_CASINHA = (702, 464, 36, 56)

# Fonte padrão do PyGame e tamanhos em pixels.
NOME_FONTE = None
TAMANHO_FONTE_TEXTO = 24
TAMANHO_FONTE_VITORIA = 36

# Volume entre 0.0 (mudo) e 1.0 (máximo).
VOLUME_LATIDO = 0.4
VOLUME_VITORIA = 0.5

# Valores possíveis para o estado da partida.
ESTADO_MENU = "menu"
ESTADO_JOGANDO = "jogando"
ESTADO_VITORIA = "vitoria"

# cenario do rio (as imgs tao em assets/imagens/cenario)
PASTA_CENARIO = PASTA_IMAGENS / "cenario"
CAMINHO_IMAGEM_CENARIO = PASTA_CENARIO / "cenario.png"

# img da colisao: o q ta pintado de vermelho o cao n atravessa
# (a agua e os troncos das arvores grandes). da pra editar no paint msm
CAMINHO_COLISAO_CENARIO = PASTA_CENARIO / "colisao.png"

# copas das 3 arvores grandes, recortadas do cenario pra ficarem na frente
# do cao. cada uma: arquivo, posicao dentro do cenario e a altura do chao
# onde fica o tronco (tb dentro do cenario)
COPAS_ARVORES = (
    ("copa_esquerda.png", (98, 106), 246),
    ("copa_direita.png", (468, 30), 172),
    ("copa_baixo.png", (34, 352), 512),
)

# quadros da agua mexendo: agua_0.png, agua_1.png...
QUANTIDADE_QUADROS_AGUA = 8
VELOCIDADE_ANIMACAO_AGUA = 7  # quadros por seg

# o cenario fica embaixo do painel
POSICAO_CENARIO = (0, ALTURA_PAINEL)

# no cenario as coisas sao menores, entao o cao e os itens tb diminuem
TAMANHO_CAO_CENARIO = (48, 48)
VELOCIDADE_CAO_CENARIO = 180.0
POSICAO_INICIAL_CAO_CENARIO = (590, 340)
# so os pes do cao batem nas coisas, assim ele consegue passar atras das copas
ALTURA_PES_CAO = 12

# itens no cenario, cada um num canto do mapa (pra pegar o osso e a bola tem q passar pela ponte)
TAMANHO_ITEM_CENARIO = (32, 32)
TAMANHO_OSSO_CENARIO = (40, 24)  # msm proporcao do TAMANHO_OSSO
TAMANHO_COMIDA_CENARIO = (37, 32)
POSICAO_OSSO_CENARIO = (29, 249)
POSICAO_BOLA_CENARIO = (114, 326)
POSICAO_COLEIRA_CENARIO = (674, 124)
POSICAO_COMIDA_CENARIO = (622, 544)

# casinha menor no canto de baixo na direita, a porta diminuiu junto
TAMANHO_CASINHA_CENARIO = (76, 99)
POSICAO_CASINHA_CENARIO = (724, 501)
AREA_ENTRADA_CASINHA_CENARIO = (748, 557, 27, 43)

# lugares onde os itens podem aparecer (centro de cada item, na tela).
# todos foram conferidos: nao ficam na agua, embaixo das copas nem na casinha
LUGARES_ITENS_CENARIO = (
    (49, 261), (60, 120), (140, 165), (255, 140), (250, 300),
    (190, 370), (430, 330), (560, 305), (690, 230), (740, 370),
    (640, 420), (500, 430), (560, 520), (465, 560), (300, 565),
)

# quanto tempo (em segundos) cada item fica num lugar antes de pular pra outro,
# e quanto tempo antes de pular ele comeca a piscar
TEMPO_ITEM_NO_LUGAR = 12.0
TEMPO_PISCANDO = 1.5