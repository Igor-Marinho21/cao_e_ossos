# Pessoa 1: dados iniciais do cão.

import pygame

from configuracoes import (
    ALTURA_PAINEL,
    ALTURA_TELA,
    LARGURA_TELA,
    CAMINHO_IMAGEM_CAO,
    CAMINHO_IMAGEM_CAO_ANDANDO,
    POSICAO_INICIAL_CAO,
    TAMANHO_CAO,
    VELOCIDADE_CAO,
)


class Cao:
    def __init__(self):
        self.tamanho = TAMANHO_CAO
        parado = pygame.image.load(str(CAMINHO_IMAGEM_CAO)).convert_alpha()
        andando = pygame.image.load(str(CAMINHO_IMAGEM_CAO_ANDANDO)).convert_alpha()
        self.quadros = [
            pygame.transform.scale(parado, self.tamanho),
            pygame.transform.scale(andando, self.tamanho),
        ]
        self.imagem = self.quadros[0]

        # Posição pelo canto superior esquerdo, em pixels.
        self.posicao = pygame.Vector2(POSICAO_INICIAL_CAO)
        self.rect = self.imagem.get_rect(topleft=self.posicao)
        self.velocidade = VELOCIDADE_CAO

        # Componentes de direção: -1, 0 ou 1. Começam sem movimento.
        self.direcao_x = 0
        self.direcao_y = 0

        # Controle da animação.
        self.olhando_esquerda = False
        self.tempo_animacao = 0.0

    def atualizar(self, teclas, dt): #movimentação do cão
        direita = teclas[pygame.K_RIGHT] or teclas[pygame.K_d]
        esquerda = teclas[pygame.K_LEFT] or teclas[pygame.K_a]
        baixo = teclas[pygame.K_DOWN] or teclas[pygame.K_s]
        cima = teclas[pygame.K_UP] or teclas[pygame.K_w]

        self.direcao_x = int(direita) - int(esquerda)
        self.direcao_y = int(baixo) - int(cima)

        direcao = pygame.Vector2(self.direcao_x, self.direcao_y)
        andando = direcao.length_squared() > 0
        if andando:
            direcao = direcao.normalize()

        self.posicao += direcao * self.velocidade * dt
        self.posicao.x = max(0, min(self.posicao.x, LARGURA_TELA - self.rect.width))
        self.posicao.y = max(
            ALTURA_PAINEL, min(self.posicao.y, ALTURA_TELA - self.rect.height)
        )
        self.rect.topleft = (round(self.posicao.x), round(self.posicao.y))

        # Vira para o lado em que está andando.
        if self.direcao_x < 0:
            self.olhando_esquerda = True
        elif self.direcao_x > 0:
            self.olhando_esquerda = False

        # Alterna entre parado e andando enquanto se move.
        if andando:
            self.tempo_animacao += dt
            indice = int(self.tempo_animacao * 8) % 2
        else:
            self.tempo_animacao = 0.0
            indice = 0

        imagem = self.quadros[indice]
        if self.olhando_esquerda:
            imagem = pygame.transform.flip(imagem, True, False)
        self.imagem = imagem

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)