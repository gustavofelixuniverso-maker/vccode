sair = True
while sair:
    print('sair do codigo?')
    print("s/n")
    SAIR = input()
    if SAIR == "s":
        sair = False
    else:
        sair = True
        recuperasao = 0
        b1 = b2 = b3 = b4 = "nao informado"
        materias = ("historia","ingles","portugues","educasao fisica","artes","ciencias","matematica","gepgrafia","pd1","pd2","pd3")
        for materia in materias:
            print(f"{materia}:")
            b1 = b2 = b3 = b4 = "nao informado"
            b1 = float(input(f"quanto voce tirou no primeiro bimestre em {materia}? "))
            if b1 >= 20:
                print(f'{b1} ta serto isso???????????')
            else:
                print(f"entao falta {20-b1} pontos pra voce pasar de ano isso da {(20-b1)/3} a cada bimestre")
                b2 = float(input(f"no segundo bimestre foi quanto em {materia}? "))
                if (b2 + b1) >= 20:
                    print(f"voce ja pasou de ano em {materia}! como ficou com {b1+b2} media {(b1 + b2)/4} em 2 bimestres {b1} e {b2} e absurdo")
                else:
                    print(f"faltam {(20 - (b1 + b2))} pra pasar de ano em {materia} da {(20 - (b1 + b2))/2} por bimestre pasavel")
                    b3 = float(input(f"no terseiro bimestre quanto voce tirou em {materia}? "))
                    if (b3 + b2 + b1) >= 20:
                        print(f"prarabems no terseiro mibertre ja pasou ({materia}) com {b1 + b2 + b3} media {(b1 +b2 +b3)/4} tirar {(b1)} , {b2} e {b3} nao e brimcadeira")
                    else:
                        print(f"faltam {(20 - b1 - b2 - b3)} pra voce pasar de ano da {(20 - b1 - b2 - b3)} a cada bimestre obvio")
                        b4 = float(input("quarto e ultomo bimestre quanto foi? " ))
                        if (b4 + b3 + b2 + b1) >= 20:
                            print(f"pasou de ano com {b1 + b2 + b3 + b4} pontos moia de {(b1 + b2 + b3 + b4)/4} seud bimestres foram:")
                        else:
                            print(f"infelismente ta de recuperasao ( ou reprovado) comntotais {(b1 + b2 + b3 + b4)}/{(b1 + b2 + b3 + b4)/4}")
                            recuperasao = (recuperasao + 1)
            print(f"{materia}:")
            print(f"1 bimestre {b1}")
            print(f"2 bimestre {b2}")
            print(f"3 bimestre {b3}")
            print(f"4 bimestre {b4}")
        print(f"voçe esta de recuperasao em {recuperasao} materias")