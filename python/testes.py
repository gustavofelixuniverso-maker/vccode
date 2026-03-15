import pygame
import random
import sys

# ===== CONFIGURAÇÕES =====
largura_grade = int(input("Digite a largura da grade (X): "))
altura_grade = int(input("Digite a altura da grade (Y): "))
numero_macas_campo = int(input("Quantas maçãs quer no campo ao mesmo tempo? "))

pygame.init()
pygame.display.set_caption("Jogo da Cobrinha")

# janela inicial
largura_tela = 800
altura_tela = 600

tela = pygame.display.set_mode((largura_tela, altura_tela), pygame.RESIZABLE)
fonte = pygame.font.SysFont(None, 36)

PRETO = (0, 0, 0)
VERDE = (0, 255, 0)
VERMELHO = (200, 0, 0)
BRANCO = (255, 255, 255)
CINZA = (100, 100, 100)

total_para_vencer = largura_grade * altura_grade

def iniciar_jogo():
    cobra = [(largura_grade // 2, altura_grade // 2)]
    macas = []
    direcao = (0, 0)

    def gerar_maca():
        espacos = []
        for x in range(largura_grade):
            for y in range(altura_grade):
                if (x, y) not in cobra and (x, y) not in macas:
                    espacos.append((x, y))
        if not espacos:
            return None
        return random.choice(espacos)

    while len(macas) < numero_macas_campo:
        nova = gerar_maca()
        if nova:
            macas.append(nova)
        else:
            break

    return cobra, macas, direcao

cobra, macas, direcao = iniciar_jogo()

fim_de_jogo = False
venceu = False
rodando = True

while rodando:
    largura_tela, altura_tela = tela.get_size()

    # tamanho automático mantendo quadrado
    tamanho_bloco = min(largura_tela // largura_grade,
                        altura_tela // altura_grade)

    offset_x = (largura_tela - tamanho_bloco * largura_grade) // 2
    offset_y = (altura_tela - tamanho_bloco * altura_grade) // 2

    for evento in pygame.event.get():
        if evento.type == pygame.QUIT:
            rodando = False

        if evento.type == pygame.VIDEORESIZE:
            tela = pygame.display.set_mode((evento.w, evento.h), pygame.RESIZABLE)

        if evento.type == pygame.KEYDOWN and not fim_de_jogo:
            if evento.key == pygame.K_UP:
                direcao = (0, -1)
            elif evento.key == pygame.K_DOWN:
                direcao = (0, 1)
            elif evento.key == pygame.K_LEFT:
                direcao = (-1, 0)
            elif evento.key == pygame.K_RIGHT:
                direcao = (1, 0)

            if direcao != (0, 0):
                nova_cabeca = (
                    (cobra[0][0] + direcao[0]) % largura_grade,
                    (cobra[0][1] + direcao[1]) % altura_grade
                )

                if nova_cabeca in cobra:
                    fim_de_jogo = True
                else:
                    cobra.insert(0, nova_cabeca)

                    if nova_cabeca in macas:
                        macas.remove(nova_cabeca)

                        if len(cobra) >= total_para_vencer:
                            fim_de_jogo = True
                            venceu = True
                        else:
                            # gerar nova maçã
                            espacos = []
                            for x in range(largura_grade):
                                for y in range(altura_grade):
                                    if (x, y) not in cobra and (x, y) not in macas:
                                        espacos.append((x, y))
                            if espacos:
                                macas.append(random.choice(espacos))
                    else:
                        cobra.pop()

        # botão reiniciar
        if evento.type == pygame.MOUSEBUTTONDOWN and fim_de_jogo:
            if botao_rect.collidepoint(evento.pos):
                cobra, macas, direcao = iniciar_jogo()
                fim_de_jogo = False
                venceu = False

    tela.fill(PRETO)

    # desenhar cobra
    for segmento in cobra:
        pygame.draw.rect(
            tela, VERDE,
            (offset_x + segmento[0] * tamanho_bloco,
             offset_y + segmento[1] * tamanho_bloco,
             tamanho_bloco,
             tamanho_bloco)
        )

    # desenhar maçãs
    for maca in macas:
        pygame.draw.rect(
            tela, VERMELHO,
            (offset_x + maca[0] * tamanho_bloco,
             offset_y + maca[1] * tamanho_bloco,
             tamanho_bloco,
             tamanho_bloco)
        )

    texto = fonte.render(f"{len(cobra)}/{total_para_vencer}", True, BRANCO)
    tela.blit(texto, (10, 10))

    if fim_de_jogo:
        msg = "VOCE VENCEU!" if venceu else "GAME OVER!"
        texto_final = fonte.render(msg, True, BRANCO)
        tela.blit(texto_final, (largura_tela // 2 - 100, altura_tela // 2 - 50))

        # desenhar botão
        botao_rect = pygame.Rect(largura_tela // 2 - 100,
                                 altura_tela // 2,
                                 200, 50)

        pygame.draw.rect(tela, CINZA, botao_rect)
        texto_botao = fonte.render("REINICIAR", True, BRANCO)
        tela.blit(texto_botao, (botao_rect.x + 35, botao_rect.y + 10))

    pygame.display.flip()

pygame.quit()
sys.exit()
while sair:
    print('sair do codigo?')
    print("s/n")
    SAIR = input()
    if SAIR == "s":
        sair = False
    else:
        sair = True