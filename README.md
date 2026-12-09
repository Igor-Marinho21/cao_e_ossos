# Cão e Ossos
Jogo feito em Python com Pygame para a disciplina de IP.
Ajude o **Byte** a coletar todos os itens e voltar para a casinha!

## Objetivo
Colete os 4 itens espalhados pelo mapa:
- Osso
- Bola
- Coleira
- Comida
Depois de pegar tudo, entre na casinha para vencer.

## Controles
| Tecla | Ação |
|---|---|
| Setas ou W A S D | Mover o Byte |
| Enter ou Espaço | Começar / jogar de novo |

## Como rodar
1. Instale o Python 3.
2. Instale as dependências:
   py -m pip install -r requirements.txt
3. Rode o jogo:
   py main.py

## Estrutura
| Arquivo | Função |
|---|---|
| `main.py` | Loop principal e integração do jogo |
| `cao.py` | Movimento e animação do Byte |
| `objetos.py` | Itens coletáveis |
| `casinha.py` | Casinha, entrada e condição de vitória |
| `interface.py` | Painel, menu, tela de vitória e sons |
| `configuracoes.py` | Tamanhos, posições, cores e caminhos |
| `assets/` | Imagens e sons |

## Equipe
- Igor
- José
- Guilherme
- João Victor
- Marília Sofia