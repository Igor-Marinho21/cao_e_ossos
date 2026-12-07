import pygame
import casinha
from cao import Cao
from configuracoes import (
    CAMINHO_IMAGEM_CASINHA,
    COR_FUNDO,
    ESTADO_JOGANDO,
    ESTADO_MENU,
    ESTADO_VITORIA,
    FPS,
    TAMANHO_CASINHA,
    TAMANHO_TELA,
    TITULO_JANELA,
    TOTAL_BOLAS,
    TOTAL_COLEIRAS,
    TOTAL_COMIDAS,
    TOTAL_OSSOS,
)
from interface import Interface
from objetos import criar_itens

def main():
    pygame.init()
    tela = pygame.display.set_mode(TAMANHO_TELA)
    pygame.display.set_caption(TITULO_JANELA)
    relogio = pygame.time.Clock()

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

    interface = Interface()
    interface.atualizar_contadores(quantidades_coletadas, quantidades_necessarias)
    estado = ESTADO_MENU
    executando = True
    while executando:
        for evento in pygame.event.get():
            if evento.type == pygame.QUIT:
                executando = False
            elif estado == ESTADO_MENU:
                if evento.type == pygame.KEYDOWN and evento.key in (
                    pygame.K_RETURN,
                    pygame.K_SPACE,
                ):
                    estado = ESTADO_JOGANDO
                elif (
                    evento.type == pygame.MOUSEBUTTONDOWN
                    and evento.button == 1
                    and interface.clicou_jogar(evento.pos)
                ):
                    estado = ESTADO_JOGANDO

            elif estado == ESTADO_VITORIA:
                clicou_botao = (
                    evento.type == pygame.MOUSEBUTTONDOWN
                    and evento.button == 1
                    and interface.clicou_reiniciar(evento.pos)
                )
                apertou_tecla = evento.type == pygame.KEYDOWN and evento.key in (
                    pygame.K_RETURN,
                    pygame.K_SPACE,
                )
                if clicou_botao or apertou_tecla:
                    cao = Cao()
                    for item in itens:
                        item.coletado = False
                    for tipo in quantidades_coletadas:
                        quantidades_coletadas[tipo] = 0
                    interface.atualizar_contadores(
                        quantidades_coletadas, quantidades_necessarias
                    )
                    estado = ESTADO_JOGANDO


        dt = relogio.tick(FPS) / 1000
        if estado == ESTADO_JOGANDO:
            cao.atualizar(pygame.key.get_pressed(), dt)
            interface.atualizar_aviso(dt)
            for item in itens:
                if not item.coletado and cao.rect.colliderect(item.rect):
                    item.coletado = True
                    quantidades_coletadas[item.tipo] += 1
                    interface.atualizar_contadores(
                        quantidades_coletadas, quantidades_necessarias
                    )
                    interface.tocar_latido()

            if casinha.cao_na_porta(cao.rect):
                faltando = casinha.itens_faltando(
                    quantidades_coletadas, quantidades_necessarias
                )
                if faltando:
                    interface.avisar_faltando(faltando)
                else:
                    estado = ESTADO_VITORIA 
                    interface.tocar_vitoria()
                    
        tela.fill(COR_FUNDO)
        if estado != ESTADO_MENU:
            casinha.desenhar(tela)

            for item in itens:
                item.desenhar(tela)
            cao.desenhar(tela)

        interface.desenhar(tela, estado)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()