# A Cãoçada de Byte

Jogo 2D feito em Python com Pygame para o projeto da disciplina de **Introdução à Programação (2026.2)** do Centro de Informática da UFPE.

O jogador controla o **Byte**, um cachorro, que precisa coletar quatro itens espalhados pelo mapa (osso, bola, coleira e comida) e depois entrar pela porta da casinha para vencer. No caminho, o Byte desvia do rio e das árvores e atravessa o rio pela ponte.

## Equipe (Grupo 13)
| [![Marília Sofia de França Silva](https://github.com/msofiaf.png?size=100)](https://github.com/msofiaf) | [![João Victor Ambe Carneiro](https://github.com/ambec3.png?size=100)](https://github.com/ambec3) | [![Igor Malta Marinho](https://github.com/Igor-Marinho21.png?size=100)](https://github.com/Igor-Marinho21) | [![Guilherme Santos do Prado](https://github.com/Guilherme-Prado10.png?size=100)](https://github.com/Guilherme-Prado10) | [![José Luiz de Sá Neto](https://github.com/jose1777.png?size=100)](https://github.com/jose1777) |
|:---:|:---:|:---:|:---:|:---:|
| [Marília Sofia de França Silva](mailto:msfs2@cin.ufpe.br) | [João Victor Ambe Carneiro](mailto:jvac2@cin.ufpe.br) | [Igor Malta Marinho](mailto:imm3@cin.ufpe.br) | [Guilherme Santos do Prado](mailto:gsp4@cin.ufpe.br) | [José Luiz de Sá Neto](mailto:jlsn2@cin.ufpe.br) |

## ▶️ Como executar
1. Instale o [Python 3](https://www.python.org/downloads/).
2. Instale as dependências:
   ```
   py -m pip install -r requirements.txt
   ```
3. Rode o jogo:
   ```
   py main.py
   ```
### Controles
| Tecla | Ação |
|---|---|
| Setas ou W, A, S, D | Mover o Byte |
| Enter ou Espaço | Começar a partida / jogar de novo |

## Principais objetivos
O jogo atende aos requisitos mínimos da disciplina:
- **Objeto controlado pelo usuário:** o Byte, movido com as setas ou com W, A, S e D.
- **Tipos de coletáveis:** quatro (osso, bola, coleira e comida), um a mais que o mínimo de três.
- **Registro por tipo:** o painel no topo da tela mostra quantos itens de cada tipo já foram coletados.
- **Orientação a objetos:** o código é organizado nas classes `Cao`, `CaoCenario`, `ItemColetavel`, `Interface` e `Cenario`.

Além do mínimo, o jogo tem menu inicial, tela de vitória com a opção de jogar de novo, cronômetro de partida com registro de melhor tempo, animação de caminhada do Byte, som de latido ao coletar um item, som de vitória e um aviso dos itens que ainda faltam quando o Byte chega à casinha antes de coletar tudo.

## 📸 Capturas de tela
| Menu inicial | Cruzando a ponte | Vitória |
|---|---|---|
| ![Menu inicial do jogo](docs/capturas/menu.png) | ![Byte cruzando a ponte com parte dos itens coletada](docs/capturas/ponte.png) | ![Tela de vitória com todos os itens coletados](docs/capturas/vitoria.png) |

## Arquitetura do projeto
Cada parte do jogo fica em um arquivo próprio, e o `main.py` junta tudo no loop principal. Os valores que podem mudar (tamanhos, posições, cores e caminhos de arquivos) ficam reunidos em `configuracoes.py`, para que não seja preciso procurar números soltos pelo código.

```
cao_e_ossos/
├── main.py            # cria a janela e os objetos e executa o loop principal
├── cao.py             # classe Cao: movimento, limites da tela e animação do Byte
├── cao_cenario.py     # classe CaoCenario: herda de Cao e acrescenta a colisão com o cenário
├── objetos.py         # classe ItemColetavel e a função criar_itens
├── casinha.py         # desenho da casinha e verificação da vitória
├── interface.py       # classe Interface: painel, contadores, cronômetro/recorde, menu, tela de vitória, avisos e sons
├── cenario.py         # classe Cenario: fundo, água animada, mapa de colisão e copas das árvores
├── configuracoes.py   # constantes do jogo
└── assets/            # imagens e sons
```

### Funcionamento do loop principal
A cada quadro, 60 vezes por segundo, o loop principal executa quatro etapas:
1. **Eventos:** lê o teclado, os cliques e o botão de fechar a janela.
2. **Atualização:** o Byte anda e testa a colisão com o cenário, e a água troca de quadro.
3. **Verificação:** se o Byte encostou em um item, o contador daquele tipo aumenta. Se ele coletou tudo e entrou na porta, a partida termina em vitória.
4. **Desenho:** fundo, casinha, itens, copas de trás, Byte, copas da frente e, por último, o painel.
A partida tem três estados: **menu**, **jogando** e **vitória**. O botão "Jogar de novo", na tela de vitória, reinicia os contadores e volta para o estado jogando.

## Ferramentas, bibliotecas e frameworks
| Ferramenta | Para que usamos | Por que escolhemos |
|---|---|---|
| Python 3 | Linguagem de todo o projeto | Exigida pela disciplina e de fácil leitura |
| Pygame (pygame-ce) | Janela, desenho, teclado, sons e colisões | Voltada a jogos 2D e já traz as classes `Rect` e `Mask`, usadas na colisão. A versão pygame-ce é mantida pela comunidade do Pygame |
| Git e GitHub | Guardar as versões do código e juntar o trabalho | Uso obrigatório na disciplina; cada pessoa trabalhou na sua branch |
| VS Code | Escrever e executar o código | Gratuito e integrado ao Python e ao Git |
| Pillow | Preparar as imagens do cenário | Gera por código o mapa de colisão, os quadros da água e as copas das árvores |
| Piskel | Desenhar e animar o sprite do Byte | Editor de pixel art gratuito, que roda no navegador |

## Divisão do trabalho
| Integrante | O que fez |
|---|---|
| [Igor](https://github.com/Igor-Marinho21) | Estrutura dos arquivos, configurações e a classe `Cao`, com movimento e limites da tela |
| [Guilherme](https://github.com/Guilherme-Prado10) | Casinha (imagem, desenho e condição de vitória) e as imagens dos itens coletáveis |
| [José](https://github.com/jose1777) | Classe `Interface` (painel, contadores, cronômetro com recorde, menu, som de coleta e tela de vitória) |
| [Marília Sofia](https://github.com/msofiaf) | Byte animado, controle com WASD, sons de latido e de vitória, aviso dos itens que faltam e README |
| [João Victor](https://github.com/ambec3) | Cenário do rio, água animada, colisão com o rio e as árvores e o Byte passando atrás das copas |

## Organização e comunicação interna
- **Código:** repositório no GitHub, com uma branch por pessoa. Antes de começar a trabalhar, cada integrante puxava a versão atualizada da `main`, e as mudanças eram enviadas em commits pequenos, um por funcionalidade.
- **Divisão por arquivos:** cada integrante ficou responsável por um ou mais arquivos, o que diminuiu os conflitos na hora de juntar o código.
- **Acompanhamento:** a planilha de checkpoints da disciplina era atualizada antes de cada checkpoint, com o que foi feito, os próximos passos e as dificuldades.
- **Comunicação:** [completar com o canal usado pela equipe, por exemplo grupo de WhatsApp ou Discord, e como eram as reuniões]

## Conceitos da disciplina utilizados
| Conceito | Onde usamos |
|---|---|
| Classes e objetos | `Cao`, `ItemColetavel`, `Interface` e `Cenario` |
| Herança | `CaoCenario` herda de `Cao` e reaproveita o construtor com `super().__init__()` |
| Laços | o `while` do loop principal e os `for` que percorrem os eventos e os itens |
| Condicionais | estados da partida, coleta dos itens e colisão |
| Listas | lista de itens e listas de quadros das animações do Byte e da água |
| Dicionários | `quantidades_coletadas` e `quantidades_necessarias`, com a contagem de cada tipo de item |
| Tuplas | posições, tamanhos e cores em `configuracoes.py` |
| Funções e módulos | funções como `criar_itens` e `verificar_vitoria`, e um arquivo para cada parte do jogo |

## Desafios, erros e lições aprendidas

### Qual foi o maior erro cometido durante o projeto? Como lidamos com ele?
O maior erro foi trabalhar em versões desatualizadas do código. Algumas branches ficaram para trás da `main`, e mais de uma pessoa mexeu no mesmo arquivo ao mesmo tempo. Na hora de juntar, isso gerou conflito no `configuracoes.py`. Resolvemos o conflito linha por linha e combinamos três regras: puxar a `main` antes de começar, conferir a branch antes de cada commit e decidir antes quem mexe em cada arquivo.

### Qual foi o maior desafio enfrentado durante o projeto? Como lidamos com ele?
O maior desafio foi a colisão com o cenário. O Byte não pode atravessar o rio nem as árvores, precisa cruzar o rio pela ponte e deve aparecer atrás das copas quando passa por trás de uma árvore. A solução foi usar um mapa de colisão em imagem, em que as áreas vermelhas bloqueiam a passagem, testar a colisão só pelos pés do Byte e desenhar cada copa antes ou depois dele, conforme a altura em que ele está na tela.

### Quais as lições aprendidas durante o projeto?
- Garantir primeiro os requisitos mínimos e só depois acrescentar melhorias.
- Dividir o código em classes e arquivos permite que cada pessoa cuide da sua parte sem atrapalhar as outras.
- Usar a branch certa, puxar a `main` antes de começar e fazer commits pequenos evita a maior parte dos conflitos no Git.

---

<p align="center">
  <img src="https://portal.cin.ufpe.br/wp-content/uploads/2020/06/cropped-iconecin-32x32.png" alt="Logo do CIn" width="32"/><br>
  Projeto desenvolvido para a disciplina de Introdução à Programação, Centro de Informática (CIn) da UFPE, 2026.2.
</p>