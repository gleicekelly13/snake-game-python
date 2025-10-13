import pygame
import sys
import random

# Inicializa o  pygame
pygame.init()
pygame.mixer.init()

# Configurações da tela
largura = 600
altura = 400
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Snake Game")

# Cores
PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERDE_MENTA = (152, 255, 152)
VERMELHO = (255, 0, 0)
BRANCO = (255, 255, 255)
AMARELO = (255, 255, 0)

# Sons
pygame.mixer.music.load("zinali__young-guy-loop-fundo.mp3")  # Música de fundo
som_comida = pygame.mixer.Sound("pop-efeito.mp3")  # Som ao comer
som_derrota = pygame.mixer.Sound("akelley6__pinko-final.wav")  # Som ao perder

# Fonte
fonte = pygame.font.SysFont("arial", 25)
fonte_titulo = pygame.font.SysFont("arial", 50, True)

# Carrega background
background = pygame.image.load("background_verde_claro.jpg")
background = pygame.transform.scale(background,(largura, altura))

# Função para mostrar texto na tela
def mostrar_texto(mensagem, cor, posicao, fonte_usada=fonte):
    texto = fonte_usada.render(mensagem, True, cor)
    tela.blit(texto, posicao)

# Tela inicial
def tela_inicial():
    pygame.mixer.music.play(-1)  # -1 faz repetir em loop

    while True:
        tela.blit(background, (0, 0))
        mostrar_texto(" SNAKE GAME ", VERDE, (largura/2 - 150, altura/2 - 80), fonte_titulo)
        mostrar_texto("Pressione ENTER para começar", BRANCO, (largura/2 - 100, altura/2))
        mostrar_texto("Use as setas do teclado para mover", BRANCO, (largura/2 - 190, altura/2 + 40))
        pygame.display.update()

        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_RETURN:
                    return  # Sai da tela inicial e começa o jogo
# Função principal do jogo
def jogo():
    cobra_tamanho = 20
    cobra_x = 100
    cobra_y = 100
    velocidade = 20
    mov_x = 0
    mov_y = 0
    corpo_cobra = [[cobra_x, cobra_y]] # lista que guarda as partes do corpo
    tamanho_cobra = 1
    pontos = 0

    # Posição inicial da comida(aleatória)
    comida_x = round(random.randrange(0, largura - cobra_tamanho) / 20.0) * 20
    comida_y = round(random.randrange(0, altura - cobra_tamanho) / 20.0) * 20

    # Loop principal
    clock = pygame.time.Clock()
    rodando = True
    game_over = False

    while rodando:
        while game_over:
            tela.fill(PRETO)
            mostrar_texto("Você perdeu!", VERMELHO, (largura/2 - 80, altura/2 - 50))
            mostrar_texto(f"Pontuação final: {pontos}", BRANCO, (largura/2 - 100, altura/2))
            mostrar_texto("Pressione ENTER para jogar novamente", AMARELO, (largura/2 - 100, altura/2 + 40))
            pygame.display.update()

            for event in pygame.event.get():
                if event.type == pygame.QUIT:
                    pygame.quit()
                    sys.exit()
                if event.type == pygame.KEYDOWN:
                    if event.key == pygame.K_RETURN:
                        som_derrota.stop()
                        pygame.mixer.music.play(-1)
                        jogo()  # Reinicia o jogo

        # Captura eventos
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                pygame.quit()
                sys.exit()
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_UP and mov_y == 0:
                    mov_x = 0
                    mov_y = -velocidade
                if event.key == pygame.K_DOWN and mov_y == 0:
                    mov_x = 0
                    mov_y = velocidade
                if event.key == pygame.K_LEFT and mov_x == 0:
                    mov_x = -velocidade
                    mov_y = 0
                if event.key == pygame.K_RIGHT and mov_x == 0:
                    mov_x = velocidade
                    mov_y = 0

        # Atualiza posição da cobrinha
        cobra_x += mov_x
        cobra_y += mov_y

        # Verifica colisão com as bordas
        if cobra_x < 0 or cobra_x >= largura or cobra_y < 0 or cobra_y >= altura:
            som_derrota.play()
            pygame.mixer.music.stop()
            game_over = True

        # Verifica colisão com a comida
        if cobra_x == comida_x and cobra_y == comida_y:
            tamanho_cobra += 1
            pontos += 10 # +10 pontos por comida
            som_comida.play()
            comida_x = round(random.randrange(0, largura - cobra_tamanho) / 20.0) * 20
            comida_y = round(random.randrange(0, altura - cobra_tamanho) / 20.0) * 20

        # Atualiza corpo da cobra
        corpo_cobra.append([cobra_x, cobra_y])
        if len(corpo_cobra) > tamanho_cobra:
            del corpo_cobra[0]

        # Verifica colisão com o próprio corpo
        for parte in corpo_cobra[:-1]:
            if parte == [cobra_x, cobra_y]:
                som_derrota.play()
                pygame.mixer.music.stop()
                game_over = True

        # Preenche fundo
        tela.blit(background, (0, 0))

        # Desenha a comida
        pygame.draw.rect(tela, VERMELHO, (comida_x, comida_y, cobra_tamanho, cobra_tamanho))

        # Desenha a cobrinha
        for parte in corpo_cobra:
            pygame.draw.rect(tela, VERDE_MENTA, (parte[0], parte[1], cobra_tamanho, cobra_tamanho))

        # Renderiza pontuação
        mostrar_texto(f"Pontuação: {pontos}", BRANCO, (10, 10))

        # Atualiza tela
        pygame.display.update()
        clock.tick(10)

# Executa o jogo
tela_inicial()
jogo()
