"""Carregamento e comportamento dos itens coletáveis."""
import random
import pygame
import math

from configuracoes import (
    CAMINHO_IMAGEM_BOLA,
    CAMINHO_IMAGEM_COLEIRA,
    CAMINHO_IMAGEM_COMIDA,
    CAMINHO_IMAGEM_OSSO,
    LUGARES_ITENS_CENARIO,
    POSICOES_BOLAS,
    POSICOES_COLEIRAS,
    POSICOES_COMIDAS,
    POSICOES_OSSOS,
    POSICAO_BOLA_CENARIO,
    POSICAO_COLEIRA_CENARIO,
    POSICAO_COMIDA_CENARIO,
    POSICAO_OSSO_CENARIO,
    TAMANHO_BOLA,
    TAMANHO_COLEIRA,
    TAMANHO_COMIDA,
    TAMANHO_COMIDA_CENARIO,
    TAMANHO_ITEM_CENARIO,
    TAMANHO_OSSO,
    TAMANHO_OSSO_CENARIO,
    TEMPO_ITEM_NO_LUGAR,
    TEMPO_PISCANDO,
)

class ItemColetavel:
    def __init__(self, tipo, caminho_imagem, posicao, tamanho):
        self.tipo = tipo
        self.coletado = False
        self.tempo_no_lugar = 0.0  # segundos desde que chegou no lugar atual
        self.tempo_limite = TEMPO_ITEM_NO_LUGAR  # quanto tempo fica neste lugar
        imagem = pygame.image.load(str(caminho_imagem)).convert_alpha()
        self.imagem = pygame.transform.scale(imagem, tamanho)
        self.rect = self.imagem.get_rect(topleft=posicao)

    def desenhar(self, tela):
        if self.coletado:
            return
        # no finalzinho do tempo o item pisca, avisando que vai mudar de lugar
        falta = self.tempo_limite - self.tempo_no_lugar
        if falta < TEMPO_PISCANDO and int(self.tempo_no_lugar * 8) % 2 == 1:
            return
        tempo = pygame.time.get_ticks() * 0.005
        deslocamento_y = round(math.sin(tempo + self.rect.x * 0.02) * 3)
        tela.blit(self.imagem, (self.rect.x, self.rect.y + deslocamento_y))

    def mudar_lugar(self, centro):
        self.rect.center = centro
        self.tempo_no_lugar = 0.0  # segundos desde que chegou no lugar atual
        # cada vez sorteia quanto tempo fica (entre 60% e 100% do tempo maximo),
        # assim os itens nao somem todos juntos
        self.tempo_limite = random.uniform(TEMPO_ITEM_NO_LUGAR * 0.6, TEMPO_ITEM_NO_LUGAR)

def criar_itens():
    configuracoes_itens = (
        ("osso", CAMINHO_IMAGEM_OSSO, POSICOES_OSSOS, TAMANHO_OSSO),
        ("bola", CAMINHO_IMAGEM_BOLA, POSICOES_BOLAS, TAMANHO_BOLA),
        ("coleira", CAMINHO_IMAGEM_COLEIRA, POSICOES_COLEIRAS, TAMANHO_COLEIRA),
        ("comida", CAMINHO_IMAGEM_COMIDA, POSICOES_COMIDAS, TAMANHO_COMIDA),
    )
    return [
        ItemColetavel(tipo, caminho, posicao, tamanho)
        for tipo, caminho, posicoes, tamanho in configuracoes_itens
        for posicao in posicoes
    ]

# msm coisa do criar_itens mas com os itens menores e nos lugares do cenario do rio
def criar_itens_cenario():
    configuracoes_itens = (
        ("osso", CAMINHO_IMAGEM_OSSO, POSICAO_OSSO_CENARIO, TAMANHO_OSSO_CENARIO),
        ("bola", CAMINHO_IMAGEM_BOLA, POSICAO_BOLA_CENARIO, TAMANHO_ITEM_CENARIO),
        ("coleira", CAMINHO_IMAGEM_COLEIRA, POSICAO_COLEIRA_CENARIO, TAMANHO_ITEM_CENARIO),
        ("comida", CAMINHO_IMAGEM_COMIDA, POSICAO_COMIDA_CENARIO, TAMANHO_COMIDA_CENARIO),
    )
    return [
        ItemColetavel(tipo, caminho, posicao, tamanho)
        for tipo, caminho, posicao, tamanho in configuracoes_itens
    ]

# sorteia um lugar diferente para cada item (no comeco de cada partida)
def sortear_lugares(itens):
    lugares = random.sample(LUGARES_ITENS_CENARIO, len(itens))
    for i in range(len(itens)):
        itens[i].mudar_lugar(lugares[i])
        # cada item comeca o relogio num ponto diferente, assim eles nao
        # mudam de lugar todos ao mesmo tempo
        itens[i].tempo_no_lugar = random.uniform(0, itens[i].tempo_limite / 2)

# durante a partida: quando o tempo de um item acaba, ele pula para um lugar
# livre (sem outro item e longe do cao, para nao aparecer em cima dele)
def mover_itens(itens, rect_cao, dt):
    for item in itens:
        if item.coletado:
            continue
        item.tempo_no_lugar += dt
        if item.tempo_no_lugar < item.tempo_limite:
            continue

        ocupados = []
        for outro in itens:
            if outro is not item and not outro.coletado:
                ocupados.append(outro.rect.center)

        livres = []
        for lugar in LUGARES_ITENS_CENARIO:
            longe_do_cao = abs(lugar[0] - rect_cao.centerx) + abs(lugar[1] - rect_cao.centery) > 150
            if lugar not in ocupados and lugar != item.rect.center and longe_do_cao:
                livres.append(lugar)

        if livres:
            item.mudar_lugar(random.choice(livres))
        else:
            item.tempo_no_lugar = 0.0  # sem lugar livre agora: fica onde esta