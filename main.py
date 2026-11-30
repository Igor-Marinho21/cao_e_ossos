import pygame

import casinha
from cao import Cao
from configuracoes import (
    ALTURA_PAINEL,
    ALTURA_TELA,
    CAMINHO_IMAGEM_CASINHA,
    COR_FUNDO,
    COR_PAINEL,
    COR_TEXTO,
    COR_VITORIA,
    ESTADO_JOGANDO,
    ESTADO_VITORIA,
    FPS,
    LARGURA_TELA,
    TAMANHO_CASINHA,
    TAMANHO_TELA,
    TITULO_JANELA,
    TOTAL_BOLAS,
    TOTAL_COLEIRAS,
    TOTAL_COMIDAS,
    TOTAL_OSSOS,
)
from objetos import criar_itens


def main():
    pygame.init()
    tela = pygame.display.set_mode(TAMANHO_TELA)
    pygame.display.set_caption(TITULO_JANELA)
    relogio = pygame.time.Clock()
    fonte = pygame.font.Font(None, 24)
    fonte_vitoria = pygame.font.Font(None, 48)

    cao = Cao()
    imagem_casinha = pygame.image.load(str(CAMINHO_IMAGEM_CASINHA)).convert_alpha()
    casinha.imagem = pygame.transform.scale(imagem_casinha, TAMANHO_CASINHA)
    itens = criar_itens()

    quantidades_coletadas = {"osso": 0, "bola": 0, "coleira": 0, "comida": 0}
    quantidades_necessarias = {
        "osso": TOTAL_OSSOS,
        "bola": TOTAL_BOLAS,
        "coleira": TOTAL_COLEIRAS,
        "comida": TOTAL_COMIDAS,
    }

    estado = ESTADO_JOGANDO
    executando = True
    while executando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                executando = False

        dt = relogio.tick(FPS) / 1000
        if estado == ESTADO_JOGANDO:
            cao.atualizar(pygame.key.get_pressed(), dt)

            for item in itens:
                if not item.coletado and cao.rect.colliderect(item.rect):
                    item.coletado = True
                    quantidades_coletadas[item.tipo] += 1

            if casinha.verificar_vitoria(
                cao.rect, quantidades_coletadas, quantidades_necessarias
            ):
                estado = ESTADO_VITORIA

        tela.fill(COR_FUNDO)
        pygame.draw.rect(tela, COR_PAINEL, (0, 0, LARGURA_TELA, ALTURA_PAINEL))
        casinha.desenhar(tela)

        for item in itens:
            item.desenhar(tela)
        cao.desenhar(tela)

        rotulos = (
            ("Osso", "osso"),
            ("Bola", "bola"),
            ("Coleira", "coleira"),
            ("Comida", "comida"),
        )
        x = 14
        for rotulo, tipo in rotulos:
            texto = fonte.render(
                f"{rotulo}: {quantidades_coletadas[tipo]}/{quantidades_necessarias[tipo]}",
                True,
                COR_TEXTO,
            )
            tela.blit(texto, (x, 12))
            x += texto.get_width() + 20

        instrucao = fonte.render(
            "Use as setas para coletar tudo e depois entre na casinha.",
            True,
            COR_TEXTO,
        )
        tela.blit(instrucao, (14, 47))

        if estado == ESTADO_VITORIA:
            mensagem = fonte_vitoria.render("Você venceu!", True, COR_VITORIA)
            tela.blit(
                mensagem,
                mensagem.get_rect(center=(LARGURA_TELA // 2, ALTURA_TELA // 2)),
            )

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()
