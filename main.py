
import pygame
import sys

pygame.init()

# tela
largura = 800
altura = 600
tela = pygame.display.set_mode((largura, altura))
pygame.display.set_caption("Blin - Quiz")

# cores
branco = (255, 255, 255)
preto = (0, 0, 0)
verde = (0, 200, 0)
vermelho = (200, 0, 0)

# fonte
fonte = pygame.font.SysFont(None, 36)

# sistema de progresso
moedas = 0
sabedoria = 0
acertos_seguidos = 0

# carregar perguntas
def carregar_perguntas():
    lista = []
    with open("perguntas.txt", "r", encoding="utf-8") as arquivo:
        for linha in arquivo:
            partes = linha.strip().split(";")
            pergunta = partes[0]
            alternativas = partes[1:5]
            correta = int(partes[5])
            lista.append((pergunta, alternativas, correta))
    return lista

perguntas = carregar_perguntas()
indice = 0

pergunta, alternativas, resposta_correta = perguntas[indice]

# resultado
resultado = ""

def desenhar_texto(texto, x, y, cor=preto):
    texto_render = fonte.render(texto, True, cor)
    tela.blit(texto_render, (x, y))

# loop principal
while True:
    tela.fill(branco)

    # eventos
    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

        if evento.type == pygame.MOUSEBUTTONDOWN:
            mx, my = pygame.mouse.get_pos()

            for i in range(4):
                if 100 < mx < 700 and 200 + i*60 < my < 240 + i*60:
                    
                    if i == resposta_correta:
                        resultado = "Acertou!"
                        moedas += 10
                        acertos_seguidos += 1

                        if acertos_seguidos >= 3:
                            sabedoria += 1

                        indice += 1

                        if indice < len(perguntas):
                            pergunta, alternativas, resposta_correta = perguntas[indice]
                    else:
                        resultado = "Errou!"
                        acertos_seguidos = 0

    # desenhar pergunta
    desenhar_texto(pergunta, 100, 100)

    # desenhar alternativas
    for i, alt in enumerate(alternativas):
        pygame.draw.rect(tela, preto, (100, 200 + i*60, 600, 40), 2)
        desenhar_texto(alt, 120, 210 + i*60)

    # mostrar resultado
    if resultado == "Acertou!":
        desenhar_texto(resultado, 300, 500, verde)
    elif resultado == "Errou!":
        desenhar_texto(resultado, 300, 500, vermelho)

    # mostrar moedas e sabedoria
    desenhar_texto(f"Moedas: {moedas}", 10, 10)
    desenhar_texto(f"Sabedoria: {sabedoria}", 10, 40)

    pygame.display.update()