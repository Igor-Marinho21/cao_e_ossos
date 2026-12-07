# cenario do rio: desenha o fundo, faz a agua mexer e ve onde o cao n pode passar

import pygame

from configuracoes import (
    CAMINHO_COLISAO_CENARIO,
    CAMINHO_IMAGEM_CENARIO,
    COPAS_ARVORES,
    PASTA_CENARIO,
    POSICAO_CENARIO,
    QUANTIDADE_QUADROS_AGUA,
    VELOCIDADE_ANIMACAO_AGUA,
)


class Cenario:
    def __init__(self):
        self.imagem = pygame.image.load(str(CAMINHO_IMAGEM_CENARIO)).convert()
        self.rect = self.imagem.get_rect(topleft=POSICAO_CENARIO)

        # tudo q ta pintado na img de colisao vira bloqueado pro cao
        imagem_colisao = pygame.image.load(str(CAMINHO_COLISAO_CENARIO)).convert_alpha()
        self.mascara_colisao = pygame.mask.from_surface(imagem_colisao)

        # a agua eh uma camada transparente por cima do fundo, cada quadro
        # tem o brilho e a cachoeira num lugar dif, ai parece q ta mexendo
        self.quadros_agua = []
        for numero in range(QUANTIDADE_QUADROS_AGUA):
            caminho = PASTA_CENARIO / f"agua_{numero}.png"
            self.quadros_agua.append(pygame.image.load(str(caminho)).convert_alpha())
        self.tempo = 0.0

        # copas: img, posicao na tela e onde fica o chao do tronco (tb na tela)
        self.copas = []
        for arquivo, (x, y), chao in COPAS_ARVORES:
            imagem = pygame.image.load(str(PASTA_CENARIO / arquivo)).convert_alpha()
            posicao = (self.rect.x + x, self.rect.y + y)
            self.copas.append((imagem, posicao, self.rect.y + chao))

    def atualizar(self, dt):
        self.tempo += dt

    def desenhar(self, tela):
        tela.blit(self.imagem, self.rect)
        indice = int(self.tempo * VELOCIDADE_ANIMACAO_AGUA) % len(self.quadros_agua)
        tela.blit(self.quadros_agua[indice], self.rect)

    # qm ta mais embaixo na tela fica na frente. se o tronco ta mais embaixo
    # q os pes do cao, o cao ta atras da arvore e a copa cobre ele
    def desenhar_copas(self, tela, pes_do_cao, na_frente_do_cao):
        for imagem, posicao, chao in self.copas:
            arvore_na_frente = chao > pes_do_cao
            if arvore_na_frente == na_frente_do_cao:
                tela.blit(imagem, posicao)

    # da True se o rect encostar em alguma parte bloqueada
    def bloqueado(self, rect):
        area = pygame.Mask(rect.size, fill=True)
        deslocamento = (rect.x - self.rect.x, rect.y - self.rect.y)
        return self.mascara_colisao.overlap(area, deslocamento) is not None
