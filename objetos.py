"""Carregamento e comportamento dos itens coletáveis."""

import pygame

from configuracoes import (
    CAMINHO_IMAGEM_BOLA,
    CAMINHO_IMAGEM_COLEIRA,
    CAMINHO_IMAGEM_COMIDA,
    CAMINHO_IMAGEM_OSSO,
    POSICOES_BOLAS,
    POSICOES_COLEIRAS,
    POSICOES_COMIDAS,
    POSICOES_OSSOS,
    TAMANHO_BOLA,
    TAMANHO_COLEIRA,
    TAMANHO_COMIDA,
    TAMANHO_OSSO,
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
            tela.blit(self.imagem, self.rect)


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
