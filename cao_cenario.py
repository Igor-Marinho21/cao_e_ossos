# cao do cenario do rio: anda igual o Cao normal mas n atravessa agua nem arvore

import pygame

from cao import Cao
from configuracoes import (
    ALTURA_PAINEL,
    ALTURA_PES_CAO,
    ALTURA_TELA,
    LARGURA_TELA,
    TAMANHO_CAO_CENARIO,
    VELOCIDADE_CAO_CENARIO,
)


class CaoCenario(Cao):
    def __init__(self, posicao, cenario):
        super().__init__()
        self.cenario = cenario

        # diminui os desenhos pro tamanho do cenario
        self.quadros = [
            pygame.transform.scale(quadro, TAMANHO_CAO_CENARIO) for quadro in self.quadros
        ]
        self.imagem = self.quadros[0]
        self.velocidade = VELOCIDADE_CAO_CENARIO

        # o png tem uma borda transparente, ai a colisao usa so a parte desenhada
        self.area_visivel = self.quadros[0].get_bounding_rect()
        self.rect = pygame.Rect(posicao, self.area_visivel.size)
        self.posicao = pygame.Vector2(self.rect.topleft)

    def atualizar(self, teclas, dt):
        # setas ou WASD, igual no Cao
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
        movimento = direcao * self.velocidade * dt

        # anda primeiro na horizontal e dps na vertical, assim se bater numa
        # arvore andando na diagonal ele continua deslizando pro outro lado
        self.mover(movimento.x, 0)
        self.mover(0, movimento.y)

        self.animar(dt, andando)

    def mover(self, dx, dy):
        anterior = pygame.Vector2(self.posicao)
        self.posicao.x += dx
        self.posicao.y += dy
        self.posicao.x = max(0, min(self.posicao.x, LARGURA_TELA - self.rect.width))
        self.posicao.y = max(
            ALTURA_PAINEL, min(self.posicao.y, ALTURA_TELA - self.rect.height)
        )
        self.rect.topleft = (round(self.posicao.x), round(self.posicao.y))

        # se os pes foram pra um lugar bloqueado volta pra onde tava
        if self.cenario.bloqueado(self.rect_pes()):
            self.posicao = anterior
            self.rect.topleft = (round(anterior.x), round(anterior.y))

    # faixa de baixo do cao, eh ela q bate na agua e nos troncos
    def rect_pes(self):
        return pygame.Rect(
            self.rect.x, self.rect.bottom - ALTURA_PES_CAO, self.rect.width, ALTURA_PES_CAO
        )

    def animar(self, dt, andando):
        if self.direcao_x < 0:
            self.olhando_esquerda = True
        elif self.direcao_x > 0:
            self.olhando_esquerda = False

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
        posicao_imagem = (
            self.rect.x - self.area_visivel.x,
            self.rect.y - self.area_visivel.y,
        )
        tela.blit(self.imagem, posicao_imagem)
