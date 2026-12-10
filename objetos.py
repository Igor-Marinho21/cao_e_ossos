"""Carregamento e comportamento dos itens coletáveis."""

import pygame
import math

from configuracoes import (
    CAMINHO_IMAGEM_BOLA,
    CAMINHO_IMAGEM_COLEIRA,
    CAMINHO_IMAGEM_COMIDA,
    CAMINHO_IMAGEM_OSSO,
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
)


class ItemColetavel:
    def __init__(self, tipo, caminho_imagem, posicao, tamanho):
        self.tipo = tipo
        self.coletado = False
        imagem = pygame.image.load(str(caminho_imagem)).convert_alpha()
        self.imagem = pygame.transform.scale(imagem, tamanho)
        self.rect = self.imagem.get_rect(topleft=posicao)

    def desenhar(self, tela):
        if not self.coletado:
            tempo = pygame.time.get_ticks() * 0.005
            deslocamento_y = round(math.sin(tempo + self.rect.x * 0.02) * 3)
            tela.blit(self.imagem, (self.rect.x, self.rect.y + deslocamento_y))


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
