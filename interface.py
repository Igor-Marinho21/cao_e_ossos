# Módulo responsável pela interface gráfica (Painel, menu, vitoria e avisos)

import pygame

from configuracoes import (
    ALTURA_PAINEL,
    ALTURA_TELA,
    CAMINHO_SOM_LATIDO,
    CAMINHO_SOM_VITORIA,
    COR_PAINEL,
    COR_TEXTO,
    COR_VITORIA,
    ESTADO_MENU,
    ESTADO_VITORIA,
    LARGURA_TELA,
    NOME_FONTE,
    TAMANHO_FONTE_TEXTO,
    TAMANHO_FONTE_VITORIA,
    TITULO_JANELA,
    VOLUME_LATIDO,
    VOLUME_VITORIA,
)

class Interface:
    def __init__(self):
        # criei o retângulo do painel superior e separei três tamanhos de fonte para dar hierarquia visual entre os textos comuns, botões/ e o titulo do menu
        self.rect_painel = pygame.Rect(0, 0, LARGURA_TELA, ALTURA_PAINEL)
        self.fonte_texto = pygame.font.Font(NOME_FONTE, TAMANHO_FONTE_TEXTO)
        self.fonte_vitoria = pygame.font.Font(NOME_FONTE, TAMANHO_FONTE_VITORIA)
        self.fonte_titulo = pygame.font.Font(NOME_FONTE, 56)
        
        # Usei uma tupla de pares para percorrer os itens com um único laço sem precisar repetir o codigo a cada coletavel
        self.rotulos = (
            ("Osso", "osso"),
            ("Bola", "bola"),
            ("Coleira", "coleira"),
            ("Comida", "comida"),
        )
        self.texto_instrucoes = "Use as setas ou WASD para coletar tudo e depois entre na casinha."
        self.texto_vitoria = "Você venceu!"
        self.posicao_inicial_contadores = (20, 12)
        self.espacamento_contadores = 24
        self.posicao_instrucoes = (20, 46)

        # Controle do aviso temporario quando o jogador tenta entrar na casinha faltando itens
        self.superficie_aviso = None
        self.tempo_aviso = 0.0

        # última foi a adição de cronometro para tentar bater o próprio tempo aparecendo indicação de "Records"
        self.tempo_partida = 0.0
        self.melhor_tempo = None
        self.superficie_tempo_vitoria = None
        self.rect_tempo_vitoria = None

        # Para a pessoa poder jogar denovo dps de ganhar
        # Pré-renderizado para não gastar processamento renderizando o mesmo texto a cada frame do jogo
        self.centro_mensagem_vitoria = (LARGURA_TELA // 2, 235)
        self.superficies_contadores = []
        self.superficie_instrucoes = self.fonte_texto.render(
            self.texto_instrucoes, True, COR_TEXTO
        )
        self.superficie_vitoria = self.fonte_vitoria.render(
            self.texto_vitoria, True, COR_VITORIA
        )
        self.rect_vitoria = self.superficie_vitoria.get_rect(
            center=self.centro_mensagem_vitoria
        )

        self.rect_card_vitoria = pygame.Rect(0, 0, 420, 235)
        self.rect_card_vitoria.center = (LARGURA_TELA // 2, ALTURA_TELA // 2)
        self.rect_botao_reiniciar = pygame.Rect(0, 0, 260, 56)
        self.rect_botao_reiniciar.center = (LARGURA_TELA // 2, 355)
        self.superficie_botao_reiniciar = self.fonte_vitoria.render(
            "Jogar de novo", True, COR_PAINEL
        )
        self.rect_texto_reiniciar = self.superficie_botao_reiniciar.get_rect(
            center=self.rect_botao_reiniciar.center
        )

        self.rect_card_menu = pygame.Rect(0, 0, 500, 300)
        self.rect_card_menu.center = (LARGURA_TELA // 2, ALTURA_TELA // 2)
        self.superficie_titulo = self.fonte_titulo.render(
            TITULO_JANELA, True, COR_VITORIA
        )
        self.rect_titulo = self.superficie_titulo.get_rect(
            center=(LARGURA_TELA // 2, 215)
        )
        self.rect_botao_jogar = pygame.Rect(0, 0, 220, 56)
        self.rect_botao_jogar.center = (LARGURA_TELA // 2, 305)
        self.superficie_botao_jogar = self.fonte_vitoria.render(
            "Jogar", True, COR_PAINEL
        )
        self.rect_texto_jogar = self.superficie_botao_jogar.get_rect(
            center=self.rect_botao_jogar.center
        )
        self.superficie_dica_menu = self.fonte_texto.render(
            "Clique em Jogar ou aperte ENTER para começar", True, COR_TEXTO
        )
        self.rect_dica_menu = self.superficie_dica_menu.get_rect(
            center=(LARGURA_TELA // 2, 390)
        )
        self.caminho_som_latido = CAMINHO_SOM_LATIDO
        self.volume_latido = VOLUME_LATIDO
        self.som_latido = None
        self.som_vitoria = None
        self.carregar_som()

    # Verifica Mixer no Pygame se está iniciando com o arquivo latido.wav (ainda vou colocar o asset) -> Fiz pra nao travar se nao existir -> Na epoca ainda não tinha o latido, mas agora tem... 

    def carregar_som(self):
        if pygame.mixer.get_init() and self.caminho_som_latido.exists():
            self.som_latido = pygame.mixer.Sound(str(self.caminho_som_latido))
            self.som_latido.set_volume(self.volume_latido)
        if pygame.mixer.get_init() and CAMINHO_SOM_VITORIA.exists():
            self.som_vitoria = pygame.mixer.Sound(str(CAMINHO_SOM_VITORIA))
            self.som_vitoria.set_volume(VOLUME_VITORIA)

    def tocar_latido(self):
        if self.som_latido is not None:
            self.som_latido.play()
            
    def tocar_vitoria(self):
        if self.som_vitoria is not None:
            self.som_vitoria.play()

    def clicou_jogar(self, posicao_mouse):
        return self.rect_botao_jogar.collidepoint(posicao_mouse)

    def clicou_reiniciar(self, posicao_mouse):
        return self.rect_botao_reiniciar.collidepoint(posicao_mouse)

    # Atualizar contador, recebe os dicionarios e renderiza o texto de cada item e calcula a posição X de cada um lado a lado

    def atualizar_contadores(self, quantidades_coletadas, quantidades_necessarias):
        self.superficies_contadores = []
        x, y = self.posicao_inicial_contadores

        for rotulo, tipo in self.rotulos:
            coletados = quantidades_coletadas[tipo]
            total = quantidades_necessarias[tipo]
            superficie = self.fonte_texto.render(
                f"{rotulo}: {coletados}/{total}", True, COR_TEXTO
            )
            self.superficies_contadores.append((superficie, (x, y)))
            x += superficie.get_width() + self.espacamento_contadores
                     
    def avisar_faltando(self, tipos): 
        nomes = [rotulo.lower() for rotulo, tipo in self.rotulos if tipo in tipos]
        texto = "Ainda falta: " + ", ".join(nomes) + "!"
        self.superficie_aviso = self.fonte_texto.render(texto, True, COR_TEXTO)
        self.tempo_aviso = 2.0  # segundos que o aviso fica na tela

    def atualizar_aviso(self, dt):
        if self.tempo_aviso > 0:
            self.tempo_aviso -= dt
            if self.tempo_aviso <= 0:
                self.superficie_aviso = None

    # Cronometro pra a pessoa tentar bater o próprio tempo, comparando o tempo da partida com o melhor_tempo, guardo na sessão e destaco com uma mensagem diferente quando bate o record

    def reiniciar_cronometro(self):
        self.tempo_partida = 0.0
    
    def atualizar_cronometro(self, dt):
        self.tempo_partida += dt

    def registrar_vitoria(self):
        if self.melhor_tempo is None:
            self.melhor_tempo = self.tempo_partida
            texto = f'Tempo: {self.tempo_partida:.1f}s | Recorde: {self.melhor_tempo:.1f}s'
        elif self.tempo_partida < self.melhor_tempo:
            self.melhor_tempo = self.tempo_partida
            texto = f"Novo recorde: {self.tempo_partida:.1f}s!"
        else:
            texto = f"Tempo: {self.tempo_partida:.1f}s  |  Recorde: {self.melhor_tempo:.1f}s"

        self.superficie_tempo_vitoria = self.fonte_texto.render(texto, True, COR_TEXTO)
        self.rect_tempo_vitoria = self.superficie_tempo_vitoria.get_rect(center=(LARGURA_TELA // 2, 285))

    def desenhar_menu(self, tela):
        pygame.draw.rect(tela, COR_PAINEL, self.rect_card_menu, border_radius=16)
        tela.blit(self.superficie_titulo, self.rect_titulo)
        pygame.draw.rect(tela, COR_VITORIA, self.rect_botao_jogar, border_radius=12)
        tela.blit(self.superficie_botao_jogar, self.rect_texto_jogar)
        tela.blit(self.superficie_dica_menu, self.rect_dica_menu)

    def desenhar_vitoria(self, tela):
        pygame.draw.rect(tela, COR_PAINEL, self.rect_card_vitoria, border_radius=16)
        tela.blit(self.superficie_vitoria, self.rect_vitoria)
        if self.superficie_tempo_vitoria is not None:
            tela.blit(self.superficie_tempo_vitoria, self.rect_tempo_vitoria)
        pygame.draw.rect(tela, COR_VITORIA, self.rect_botao_reiniciar, border_radius=12)
        tela.blit(self.superficie_botao_reiniciar, self.rect_texto_reiniciar)
    # Desenha o fundo do painel superior todo os contadores a frase de introdução e quando estado = ESTADO_VITORIA a mensagem fica centralizada "Você venceu!"


    def desenhar(self, tela, estado):
        if estado == ESTADO_MENU:
            self.desenhar_menu(tela)
            return

        pygame.draw.rect(tela, COR_PAINEL, self.rect_painel)

        for superficie, posicao in self.superficies_contadores:
            tela.blit(superficie, posicao)

        tela.blit(self.superficie_instrucoes, self.posicao_instrucoes)
        
        if self.melhor_tempo is None:
            texto_tempo = f"Tempo: {self.tempo_partida:.1f}s"
        else:
            texto_tempo = f"Tempo: {self.tempo_partida:.1f}s | Recorde: {self.melhor_tempo:.1f}s"
        superficie_tempo = self.fonte_texto.render(texto_tempo, True, COR_TEXTO)
        rect_tempo = superficie_tempo.get_rect(topright=(LARGURA_TELA - 20, 12))
        tela.blit(superficie_tempo, rect_tempo)
        
        if self.superficie_aviso is not None and estado != ESTADO_VITORIA:
            rect_aviso = self.superficie_aviso.get_rect(
                midbottom=(LARGURA_TELA // 2, ALTURA_TELA - 20)
            )
            pygame.draw.rect(tela, COR_PAINEL, rect_aviso.inflate(24, 12), border_radius=8)
            tela.blit(self.superficie_aviso, rect_aviso)

        if estado == ESTADO_VITORIA:
            self.desenhar_vitoria(tela)

