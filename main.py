import pygame
import casinha
from cao_cenario import CaoCenario
from cenario import Cenario
from configuracoes import (
    AREA_ENTRADA_CASINHA_CENARIO,
    CAMINHO_IMAGEM_CASINHA,
    COR_FUNDO,
    ESTADO_JOGANDO,
    ESTADO_MENU,
    ESTADO_VITORIA,
    FPS,
    POSICAO_CASINHA_CENARIO,
    POSICAO_INICIAL_CAO_CENARIO,
    TAMANHO_CASINHA_CENARIO,
    TAMANHO_TELA,
    TITULO_JANELA,
    TOTAL_BOLAS,
    TOTAL_COLEIRAS,
    TOTAL_COMIDAS,
    TOTAL_OSSOS,
)
from interface import Interface
from objetos import criar_itens_cenario, mover_itens, sortear_lugares

def main():
    pygame.init()
    tela = pygame.display.set_mode(TAMANHO_TELA)
    pygame.display.set_caption(TITULO_JANELA)
    relogio = pygame.time.Clock()

    cenario = Cenario()
    cao = CaoCenario(POSICAO_INICIAL_CAO_CENARIO, cenario)
    imagem_casinha = pygame.image.load(str(CAMINHO_IMAGEM_CASINHA)).convert_alpha()
    casinha.imagem = pygame.transform.scale(imagem_casinha, TAMANHO_CASINHA_CENARIO)
    # muda a casinha e a porta dela pro lugar do cenario
    casinha.rect = pygame.Rect(POSICAO_CASINHA_CENARIO, TAMANHO_CASINHA_CENARIO)
    casinha.rect_entrada = pygame.Rect(AREA_ENTRADA_CASINHA_CENARIO)
    itens = criar_itens_cenario()
    sortear_lugares(itens)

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
                    cao = CaoCenario(POSICAO_INICIAL_CAO_CENARIO, cenario)
                    for item in itens:
                        item.coletado = False
                        sortear_lugares(itens)
                    for tipo in quantidades_coletadas:
                        quantidades_coletadas[tipo] = 0
                    interface.atualizar_contadores(
                        quantidades_coletadas, quantidades_necessarias
                    )
                    interface.reiniciar_cronometro()
                    estado = ESTADO_JOGANDO

        dt = relogio.tick(FPS) / 1000
        dt = min(dt, 0.05) 
        cenario.atualizar(dt)
        if estado == ESTADO_JOGANDO:
            cao.atualizar(pygame.key.get_pressed(), dt)
            mover_itens(itens, cao.rect, dt)
            interface.atualizar_aviso(dt)
            interface.atualizar_cronometro(dt)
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
                    interface.registrar_vitoria()
                    
        tela.fill(COR_FUNDO)
        cenario.desenhar(tela)
        if estado != ESTADO_MENU:
            casinha.desenhar(tela)

            for item in itens:
                item.desenhar(tela)
            # 1o as arvores atras do cao, dps o cao e dps as q ficam na frente dele
            cenario.desenhar_copas(tela, cao.rect.bottom, False)
            cao.desenhar(tela)
            cenario.desenhar_copas(tela, cao.rect.bottom, True)

        interface.desenhar(tela, estado)

        pygame.display.flip()

    pygame.quit()


if __name__ == "__main__":
    main()