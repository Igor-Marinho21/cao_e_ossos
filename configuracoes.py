# Configurações compartilhadas. Altere os valores deste arquivo para ajustar o jogo.
# Este projeto usa três ossos do mesmo tipo, conforme a ideia original.

from pathlib import Path

# Caminhos relativos ao projeto: funcionam mesmo se a pasta for movida.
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
TITULO_JANELA = "Cão e Ossos"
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

# Cão: posições em pixels e velocidade em pixels por segundo.
TAMANHO_CAO = (64, 64)
POSICAO_INICIAL_CAO = (60, 260)
VELOCIDADE_CAO = 240.0

# Um item de cada tipo, posicionado pelo canto superior esquerdo.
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
