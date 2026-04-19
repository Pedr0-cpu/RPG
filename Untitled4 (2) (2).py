from random import random
import time

amarelo = "\033[33m"
reset = "\033[0m"

print("funcionou?")


print("Bem-vindo ao Grandioso porem Perigoso! Mundo de ADVENTURE TIME!")
print("=" * 150)
print("Mas antes faremos um treinamento. Para que você possa sobreviver a este mundo.")
for i in range(3):
    print("Treinando... " + "." * (i + 1))
    time.sleep(1)

print("=" * 150)
print("Após 3 anos treinando.")
print("=" * 150)

print("Aventura começa agora! Você é um jovem em busca de glória e tesouros. Para começar sua jornada, você precisa se registrar na guilda local.")
print("=" * 150)
print("Você se aproxima da guilda, um prédio imponente com uma placa que diz 'Guilda dos Aventureiros'. ")
print("=" * 150)
print("Você entra na guilda e percebe um velho mestre sentado atrás de um balcão, observando os aventureiros que entram e saem.")
print("=" * 150)
print("Mestre da guilda: Bem-vindo, jovem se você quer ser um grande aventureiro, precisa estar em uma guilda.")
print("=" * 150)

registro = ""



while registro.lower() != "sim":
    registro = input("Mestre da guilda: Então jovem, Deseja se registrar na guilda? (sim/não) ")

    if registro.lower() == "não":
        print(" O mestre da guilda franze a testa: sem registro, sem aventura!")
        print("Mestre da guilda: Vou perguntar novamente se você deseja se juntar à guilda.")
        print("=" * 150)

print("Exelente escolha! Bem-vindo agora você faz parte da guilda, jovem!")
print("Então, vamos começar a criar seu registro de aventureiro.")
print("=" * 150)

nome = input("Mestre da guilda: Qual é seu nome? ")
print(f"Mestre da guilda: Ah, {nome.capitalize()}, um nome digno de um aventureiro!")

print("=" * 150)


classe = ""

while classe.lower() not in ["guerreiro", "mago"]  :
    classe = input("Mestre da guilda: Qual será sua classe? (Guerreiro ou Mago) ")

    if classe.lower() not in ["guerreiro", "mago"]:
        print("Mestre da guilda: Classe não disponível. Por favor, escolha entre Guerreiro ou Mago.")

print("=" * 150)
nivel = int(input("Mestre da guilda: Qual é seu nível? "))

print("=" * 150)

if nivel <= 0:
    print("Você não pode colocar seu nivel como 0 seu nivel será 1 " )
    nivel = 1
    
elif nivel >= 1 and nivel <= 100:
    print("Nivel registrado com secesso! ")
    print("=" * 150)

else:
    print("Você colocou um nivel acima do permitido seu nivel será 1 ")
    nivel = 1
    print("=" * 150)

print("Mestre da guilda: Registro completo! Agora você é oficialmente um aventureiro da guilda.")
print(f"Mestre da guilda: Essas são suas informações de registro: Nome: {nome.capitalize()} | Classe: {classe.capitalize()} | Nível: {nivel}")
print("=" * 150)

HP = nivel * 20
Mana = nivel * 10
ouro = 300.00

if classe.lower() == "guerreiro":
    guerreiro_bonus_hp = 0.30
    print(f"Mestre da guilda: Como um Guerreiro, você recebe um bônus de {guerreiro_bonus_hp * 100:.0f}% HP!")
    HP += HP * guerreiro_bonus_hp
    
    print("=" * 150)
if classe.lower() == "mago":   
    mago_bonus_mana = 0.30
    print(f"Mestre da guilda: Como um Mago, você recebe um bônus de {mago_bonus_mana * 100:.0f}% Mana!")
    Mana += Mana * mago_bonus_mana
    print("=" * 150)



print(f"Mestre da guilda: Para começar sua aventura, aqui estão suas estatísticas iniciais: HP: {HP} | Mana: {Mana} | {amarelo}Ouro: {ouro:.2f}{reset}")
print("=" * 150)
print("Mestre da guilda: Dei um pouco de ouro para você! Use-o  para comprar equipamentos e suprimentos para sua jornada.")
print("Mestre da guilda: Agora, vá para a cidade e prepare-se para sua aventura!")
print("=" * 150)

pocao = 12.00
bomba = 30.00
espada = 75.00
cajado_mag = 100.00
print("=" * 150)

limite_pocao = 10
limite_espada = 2 
limite_bomba = 5
limite_cajado_mag = 2


inventario = {
    "poção": 0,
    "bomba": 0,
    "espada": 0,
    "cajado mágico": 0}
 
print("Após você se registrar na guilda, Você decide ir até a cidade para comprar alguns itens para sua aventura. ")
print("=" * 150)
print("Enquanto você caminhava pela cidade, você se depara com uma tenda de um estranho mercador.")
print("O mercador tem uma aparência misteriosa, com um manto escuro e um sorriso torto.")
print("O estranho mercador te chama e te convida para conhecer seus produtos.")

print("=" * 150)
print(f"Você tem {ouro:.2f} de ouro disponível.")
print("=" * 150)

print("Estranho mercador: Olá, jovem aventureiro! Tenho os melhores itens para sua aventura. Dê uma olhada no que tenho à venda!")
print("Aqui estão os produtos à venda:")
print(f"Poção - R$ {pocao:.2f} [máx. {limite_pocao}]")
print(f"Bomba - R$ {bomba:.2f} [máx. {limite_bomba}]")
print(f"Espada - R$ {espada:.2f} [máx. {limite_espada}]")
print(f"Cajado Mágico - R$ {cajado_mag:.2f} [máx. {limite_cajado_mag}]")
print("=" * 150)

resposta_pocao = input("Estranho mercador: jovem aventureiro, gostaria de comprar poções? (sim/não) ")
print("=" * 150)

resposta_bomba = input("Estranho mercador: Também vendo bombas, estaria interessado? (sim/não) ")
print("=" * 150)
resposta_espada = input("Estranho mercador: Também gostaria de comprar uma espada? (sim/não) ")
print("=" * 150)
print("Estranho mercador: Enquanto esplorava algumas ruinas, encontrei uns cajados que ja foram de um mago")
resposta_cajado_mag = input("Estranho mercador: Você gostaria de comprar os cajados? (sim/não) ")

qtd_pocao = 0
qtd_bomba = 0
qtd_espada = 0
qtd_cajado_mag = 0


print("=" * 150)


if resposta_pocao.lower() == "sim":
    qtd_pocao = int(input("Estranho mercador: Quantas poções vai querer comprar? "))
    if qtd_pocao <= 0:
            print("Não vendo quantidades negativas! Vou considerar 0.")
            qtd_pocao = 0
    elif qtd_pocao > limite_pocao:
        print(f"Desculpe, as poções estão em alta demanda, posso só vender {limite_pocao} poções.")
        qtd_pocao = limite_pocao
print("=" * 150)

if resposta_bomba.lower() == "sim":
    qtd_bomba = int(input("Estranho mercador: Quantas bombas gostaria? "))
    if qtd_bomba <= 0:
            print("Não vendo quantidades negativas! Vou considerar 0")
            qtd_bomba = 0
    elif qtd_bomba > limite_bomba:
        print(f"Desculpe, as bombas estão em alta demanda, posso só vender {limite_bomba} bombas")
        qtd_bomba = limite_bomba
        
print("=" * 150)
    
if resposta_espada.lower() == "sim":
    qtd_espada = int(input("Estranho mercador: Quantas espadas pretende levar? "))
    if qtd_espada <= 0:
            print("Não vendo quantidades negativas! Vou considerar 0.")
            qtd_espada = 0
    elif qtd_espada > limite_espada:
        print(f"Desculpe, o estoque está acabando, só posso vender {limite_espada} espadas.")
        qtd_espada = limite_espada
print("=" * 150)

if resposta_cajado_mag.lower() == "sim":
    qtd_cajado_mag = int(input("Estranho mercador: quantos cajados pretende pegar? "))
    if qtd_cajado_mag <= 0:
            print("Não vendo quantidades negativas! Vou considerar 0")
            qtd_cajado_mag = 0
    elif qtd_cajado_mag > limite_cajado_mag:
        print(f"Infelismente, cajados magicos são raros, só tenho {limite_cajado_mag} cajados")
        qtd_cajado_mag = limite_cajado_mag

print("=" * 150)


if qtd_pocao == 0 and qtd_bomba == 0 and qtd_espada == 0 and qtd_cajado_mag == 0:
    print("Estranho mercador: Sem problemas! Talvez a próxima.")
else:
    total = (qtd_pocao * pocao) + (qtd_bomba * bomba) + (qtd_espada * espada) + (qtd_cajado_mag * cajado_mag)

    if total <= 0:
        print("Estranho mercador: O que você espera com isso? Não vendo o NADA")
    else:
        if ouro >= total:
            troco = ouro - total   
            ouro -= total       
            inventario["poção"] += qtd_pocao
            inventario["bomba"] += qtd_bomba
            inventario["espada"] += qtd_espada
            inventario["cajado mágico"] += qtd_cajado_mag

            if qtd_pocao > 0 and qtd_bomba == 0 and qtd_espada == 0 and qtd_cajado_mag == 0:
                print(f"Você comprou {qtd_pocao} poção(ões).")
                print("Estranho mercador: Ótima escolha, as poções vão te salvar em batalha!")
                print("Seu inventário agora contém:")
                for item, qtd in inventario.items():
                    print(f"{item}: {qtd}")

            elif qtd_bomba > 0 and qtd_pocao == 0 and qtd_espada == 0 and qtd_cajado_mag == 0:
                print(f"Você comprou {qtd_bomba} bomba(s).")
                print("Estranho mercador: Corajoso, hein? As bombas podem virar o jogo!")
                print("Seu inventário agora contém:")
                for item, qtd in inventario.items():
                    print(f"{item}: {qtd}")
                

            elif qtd_espada > 0 and qtd_pocao == 0 and qtd_bomba == 0 and qtd_cajado_mag == 0:
                print(f"Você comprou {qtd_espada} espada(s).")
                print("Estranho mercador: Bons olhos, as espadas são ótimas companheiras para batalhas!")
                print("Seu inventário agora contém:")
                for item, qtd in inventario.items():
                     print(f"{item}: {qtd}")

            elif qtd_cajado_mag > 0 and qtd_pocao == 0 and qtd_bomba == 0 and qtd_espada == 0:
                print(f"Você comprou {qtd_cajado_mag} cajado(s).")
                print("Estranho mercador : Sábia decisão, cajados são ótimos para lançar magias!")
                print("Seu inventário agora contém:")
                for item, qtd in inventario.items():
                    print(f"{item}: {qtd}")

            else:
                print(f"Você comprou {qtd_pocao} poção(ões), {qtd_bomba} bomba(s), {qtd_espada} espada(s) e {qtd_cajado_mag} cajado(s).")
                print("Estranho mercador: Excelente, preparado para qualquer situação!")
                print("Seu inventário agora contém:")
                for item, qtd in inventario.items():
                    print(f"{item}: {qtd}")

            print(f"Valor total: R$ {total:.2f}")
            print("=" * 150)
            print(f"Seu troco é de R$ {troco:.2f}")
            print("=" * 150)
            print(f"Você tem {ouro:.2f} de ouro restante")
            print("Você guardou seus itens no inventário.")
            print("=" * 150)
            print("Estranho mercador: Até a próxima!")
            print("=" * 150)

        else:
            print("Estranho: Você não tem ouro o suficiente. Aqui não é caridade, suma daqui!")
            print("=" * 150)

print("Após comprar seus itens, você decide seguir uma trilha que leva para as montanhas.")
print("=" * 150)
print("Enquanto você seguia a trilha, você se depara com uma enorme pedra bloqueando o caminho...")
print("=" * 150)
print("Parece que a pedra é muito pesada para ser movida, e não há outra rota visível para continuar.")
print("Você tenta empurrar a pedra, mas ela não se move nem um centímetro.")
print("=" * 150)
print("Você olha ao redor e percebe que a pedra tem algumas rachaduras, talvez seja possível destruí-la com uma bomba.")
print("Para continuar a trilha, parece que a única maneira de passar é usando uma bomba para destruir a pedra.")
print("=" * 150)

explodir = ""

if inventario["bomba"] > 0:
    print("Você verifica seu inventário e vê que tem algumas bombas disponíveis.")

    
    while explodir.lower() != "sim":
        explodir = input("Deseja usar uma bomba para explodir a pedra? (sim/não) ")
        print("=" * 150)

        if explodir.lower() == "não":
            print("Você decide não usar a bomba. E fica parado na frente da pedra.")
            print("Para continuar, a seguir a trilha. Você deve destruir a pedra que bloqueia seu caminho!.")
            print("=" * 150)




    print("Você decide usar a bomba que comprou para destruir a pedra e continuar sua aventura.")
    print("=" * 150)
    print("Você coloca a bomba nas rachaduras da pedra...")
    print("=" * 150)
    print("Você acende o pavio da bomba e rapidamente se afasta para uma distância segura...")
    print("=" * 150)
    print("Você espera ansiosamente enquanto a bomba começa a contar os segundos...")
    print("=" * 150)
    inventario["bomba"] -= 1  

    for i in range(5, 0, -1):
            print("Fssssss... " + "." * i)  
            time.sleep(1)

    print("💥 BOOOOM! A pedra foi destruída, o caminho está livre!")
    print("=" * 150)

else:
    estoque_pocao = limite_pocao - inventario["poção"]
    estoque_bomba = limite_bomba - inventario["bomba"]
    estoque_espada = limite_espada - inventario["espada"]
    estoque_cajado_mag = limite_cajado_mag - inventario["cajado mágico"]


    print("Você verifica seu inventário.")
    print("Você não tem bombas... precisa voltar para o Estranho mercador.")
    print("=" * 150)
    for i in range(3):
        print("Voltando para a cidade... " + "." * (i + 1))
        time.sleep(1)
    print("=" * 150)
    print("Você retorna à cidade e encontra o estranho mercador novamente.")
    print("=" * 150)
    print(f"Você tem {ouro:.2f} de ouro disponivel")
    print("=" * 150)
    print("Estranho mercador: Ah, de volta tão cedo? O que precisa, jovem aventureiroi?")  

    print("Aqui estão os produtos à venda:")
    print(f"Poção - R$ {pocao:.2f} [máx. {estoque_pocao}]")
    print(f"Bomba - R$ {bomba:.2f} [máx. {estoque_bomba}]")
    print(f"Espada - R$ {espada:.2f} [máx. {estoque_espada}]")
    print(f"Cajado Mágico - R$ {cajado_mag:.2f} [máx. {estoque_cajado_mag}]")
    print("=" * 150)

    resposta_pocao = input("Estranho mercador: Bravo guerreiro, precisa de poções? (sim/não) ")
    print("=" * 150)

    resposta_bomba = input("Estranho mercador: precisa de bombas? (sim/não) ")
    print("=" * 150)
    resposta_espada = input("Estranho mercador: quer comprar uma espada? (sim/não) ")
    print("=" * 150)
    resposta_cajado_mag = input("Estranho mercador: Você gostaria de comprar um cajado mágico? (sim/não) ")

    qtd_pocao = 0
    qtd_bomba = 0
    qtd_espada = 0
    qtd_cajado_mag = 0



    print("=" * 150)

    if resposta_pocao.lower() == "sim":
        qtd_pocao = int(input("Estranho mercador: Quantas poções vai querer comprar? "))
        if qtd_pocao <= 0:
                print("Não vendo quantidades negativas! Vou considerar 0.")
                qtd_pocao = 0
        elif qtd_pocao > estoque_pocao:
            print(f"Desculpe, as poções estão em alta demanda, posso só vender {estoque_pocao} poções.")
            qtd_pocao = estoque_pocao
            print("=" * 150)

    if resposta_bomba.lower() == "sim":
        qtd_bomba = int(input("Estranho mercador: Quantas bombas gostaria? "))
        if qtd_bomba <= 0:
            print("Não vendo quantidades negativas! Vou considerar 0")
            qtd_bomba = 0
        elif qtd_bomba > estoque_bomba:
            print(f"Desculpe, as bombas estão em alta demanda, posso só vender {estoque_bomba} bombas")
            qtd_bomba = estoque_bomba
        
    print("=" * 150)
    
    if resposta_espada.lower() == "sim":
        qtd_espada = int(input("Estranho mercador: Quantas espadas pretende levar? "))
        if qtd_espada <= 0:
                print("Não vendo quantidades negativas! Vou considerar 0.")
                qtd_espada = 0
        elif qtd_espada > estoque_espada:
            print(f"Desculpe, o estoque está acabando, só posso vender {estoque_espada} espadas.")
            qtd_espada = estoque_espada
        print("=" * 150)

    if resposta_cajado_mag.lower() == "sim":
        qtd_cajado_mag = int(input("Estranho mercador: quantos cajados pretende pegar? "))
        if qtd_cajado_mag <= 0:
                print("Não vendo quantidades negativas! Vou considerar 0")
                qtd_cajado_mag = 0
        elif qtd_cajado_mag > estoque_cajado_mag:
            print(f"Infelismente, cajados magicos são raros, só tenho {estoque_cajado_mag} cajados")
            qtd_cajado_mag = estoque_cajado_mag

    print("=" * 150)


    if qtd_pocao == 0 and qtd_bomba == 0 and qtd_espada == 0 and qtd_cajado_mag == 0:
        print("Estranho mercador: Sem problemas! Talvez a próxima.")
    else:
        total = (qtd_pocao * pocao) + (qtd_bomba * bomba) + (qtd_espada * espada) + (qtd_cajado_mag * cajado_mag)

        if total <= 0:
            print("Estranho mercador: O que você espera com isso? Não vendo o NADA")
        else:
            
            if ouro >= total:
                troco = ouro - total   
                ouro -= total       
                inventario["poção"] += qtd_pocao
                inventario["bomba"] += qtd_bomba
                inventario["espada"] += qtd_espada
                inventario["cajado mágico"] += qtd_cajado_mag

                if qtd_pocao > 0 and qtd_bomba == 0 and qtd_espada == 0 and qtd_cajado_mag == 0:
                    print(f"Você comprou {qtd_pocao} poção(ões).")
                    print("Estranho mercador: Ótima escolha, poções sempre ajudam em batalha!")
                    print("Seu inventário agora contém:")
                    for item, qtd in inventario.items():
                        print(f"{item}: {qtd}")

                elif qtd_bomba > 0 and qtd_pocao == 0 and qtd_espada == 0 and qtd_cajado_mag == 0:
                    print(f"Você comprou {qtd_bomba} bomba(s).")
                    print("Estranho mercador: Bombas são perigosas, use-as com sabedoria!")
                    print("Seu inventário agora contém:")
                    for item, qtd in inventario.items():
                        print(f"{item}: {qtd}")
                

                elif qtd_espada > 0 and qtd_pocao == 0 and qtd_bomba == 0 and qtd_cajado_mag == 0:
                    print(f"Você comprou {qtd_espada} espada(s).")
                    print("Estranho mercador: muito bem, espadas são ótimas para batalhas!")
                    print("Seu inventário agora contém:")
                    for item, qtd in inventario.items():
                        print(f"{item}: {qtd}")

                elif qtd_cajado_mag > 0 and qtd_pocao == 0 and qtd_bomba == 0 and qtd_espada == 0:
                    print(f"Você comprou {qtd_cajado_mag} cajado(s).")
                    print("Estranho mercador :  cajados são ótimos para lançar magias!")
                    print("Seu inventário agora contém:")
                    for item, qtd in inventario.items():
                        print(f"{item}: {qtd}")

                else:
                    print(f"Você comprou {qtd_pocao} poção(ões), {qtd_bomba} bomba(s), {qtd_espada} espada(s) e {qtd_cajado_mag} cajado(s).")
                    print("Estranho mercador: Excelente, preparado para qualquer situação!")
                    print("Seu inventário agora contém:")
                    for item, qtd in inventario.items():
                        print(f"{item}: {qtd}")

                print(f"Valor total: R$ {total:.2f}")
                print("=" * 150)
                print(f"Seu troco é de R$ {troco:.2f}")
                print("=" * 150)
                print(f"Você tem {ouro:.2f} de ouro restante")
                print("=" * 150)
                print("Você guardou seus itens no inventário.")
                print("=" * 150)
                print("Estranho mercador: volte sempre que precisar de algo!")
                print("=" * 150)

            else:
                print("Estranho: Você não tem ouro o suficiente. Aqui não é caridade, suma daqui!")
                print("=" * 150)

    print("Após visitar novamente o mercador, você retorna à trilha e encara a pedra mais uma vez.")
    print("=" * 150)


    if inventario["bomba"] > 0:
        while explodir.lower() != "sim":
            explodir = input("Deseja usar uma bomba para explodir a pedra? (sim/não) ")
            print("=" * 150)

        if explodir.lower() == "não":
            print("Você decide não usar a bomba. E fica parado na frente da pedra.")
            print("Para continuar, a seguir a trilha. Você deve destruir a pedra que bloqueia seu caminho!.")
            print("=" * 150)

        print("Você pega uma bomba do seu inventário...")
        print("=" * 150)
        print("Você posiciona a bomba em frente à pedra...")
        print("=" * 150)
        print("Você acende o pavio da bomba e rapidamente se afasta para uma distância segura...")
        print("=" * 150)
        print("Você espera ansiosamente. E tampa seus ouvidos...")
        print("=" * 150)

        inventario["bomba"] -= 1  

        for i in range(5, 0, -1):
            print("Fssssss... " + "." * i)  
            time.sleep(1)

        print("💥 BOOOOM! A pedra foi destruída, o caminho está livre!")
        print("=" * 150)


print("Após você destruir a pedra, de repente, você ouve um rugido assustador vindo da floresta.")
print("=" * 150)
print("Você vê as arvores balançando violentamente e uma sombra enorme se movendo em meio à floresta.")
print("=" * 150)
print("O rugido fica cada vez mais alto, e você percebe que um monstro gigantesco está se aproximando rapidamente em sua direção!")
print("=" * 150)
print("Ele se aproxima cada vez mais rápido.")
print("Então, de repente, UM OGRO ENORME APARECE NO CAMINHO, bloqueando sua passagem!")
print("Você olha para o ogro e percebe que ele é de uma especie rara, um ogro tanko, conhecido por sua enorme resistência fisica e força bruta.")
print("=" * 150)
ogro_hp = HP * 1.50
ogro_dano = HP * 0.10

while HP > 0 and ogro_hp > 0:
    
    dano_fisico = HP * 0.30
    dano_magico = Mana * 0.40

    print(f"Seu HP: {HP:.2f} | HP do ogro: {ogro_hp:.2f}.")
    print("=" * 150)
    print("Escolha sua ação: 1. Atacar com arma | 2. Usar magia | 3. Ver inventário | 4. Fugir")
    print("=" * 150)

    escolha = input("O que você vai fazer? ")
    print("=" * 150)

    import random

    if escolha == "1":
        print("Você decide atacar o ogro com sua arma!")
        print("=" * 150)

        if random.random() < 0.10:
            print("Você errou o ataque! O ogro não sofreu dano.")
            print("=" * 150)
        
        elif random.random() < 0.10:
            print("Você ataca, mas o ogro consegue desviar.")
            print("=" * 150)


        else:
            print("Ataque bem-sucedido! Você acerta um golpe no ogro!")
            dano_causado = dano_fisico
            
            if random.random() < 0.17:
                dano_causado *= 2
                print("CRÍTICO! Você acertou um ponto vital do ogro!")
                print("=" * 150)
            
            
            ogro_hp -= dano_causado
            print(f"Você causou {dano_causado:.2f} de dano ao ogro!")
            print("=" * 150)

        if ogro_hp <= 0:
            print("O ogro foi derrotado! Você venceu a batalha!")
            break


        if random.random() < 0.10:
            print("O ogro tentou contra-atacar, mas errou o golpe!.")
            print("=" * 150)
        elif random.random() < 0.10:
            print("O ogro tenta atacar você, mas você conseguem se esquivar.")
            print("=" * 150)
        else:
            print("O ogro contra-ataca com um golpe brutal!")
            HP -= ogro_dano

            if random.random() < 0.15:
                HP -= ogro_dano * 2
                print("O ogro acertou um golpe crítico! Você sofreu um grande dano adicional!")
                print("=" * 150)

                print(f"O ogro causou {ogro_dano:.2f} de dano em você! Seu HP agora é {HP:.2f}.")
                print("=" * 150)

        if HP <= 0:
            print("Você foi derrotado pelo ogro... Sua aventura termina aqui.")
            break

    
    elif escolha == "2":
        if Mana >= 20:
            print("Você decide usar sua magia contra o ogro!")
            print("=" * 150)
            if random.random() < 0.20:
                print("Você errou a magia! O ogro não sofreu nenhum dano!")
            
            elif random.random() < 0.10:
                print("Você ataca com magia, mas ele consegue esquivar.")



            else:
                print("Magia bem-sucedida! Você conjura um feitiço  contra o ogro!")
                dano_causado = dano_magico

                if random.random() < 0.17:
                    dano_causado *= 2
                    print("CRÍTICO! Sua magia atingiu um ponto fraco do ogro!")
                    
                    ogro_hp -= dano_causado
                    Mana -= 20

                    print(f"Você causou {dano_causado:.2f} de dano mágico ao ogro!")
                    print(f"Mana restante: {Mana:.2f}")
                    print("=" * 150)

            if ogro_hp <= 0:
                print("O ogro foi derrotado! Você venceu a batalha!")
                break
            if random.random() < 0.20:
                print("O ogro tentou contra-atacar, mas errou o golpe!.")
            
            elif random.random() < 0.10:
                print("O ogro lança um ataque contra você, mas você consegue se esquivar.")
            
            else:
                print("O ogro contra-ataca com um golpe brutal!")
                HP -= ogro_dano
                if random.random() < 0.15:
                    HP -= ogro_dano * 2
                    print("O ogro acertou um golpe crítico! Você sofreu um grande dano adicional!")

                print(f"O ogro causou {ogro_dano:.2f} de dano em você! Seu HP agora é {HP:.2f}.")
                print("=" * 150)

            if HP <= 0:
                print("Você foi derrotado pelo ogro... Sua aventura termina aqui.")
                break
        else:
            print("Você não tem mana suficiente para lançar magias!")
            print("O ogro aproveita que você não tem mais mana. Para lançar um golpe contra você")
            HP -= ogro_dano

    
    elif escolha == "3":
        print("Você verifica seu inventário e vê os seguintes itens disponíveis:")
        for item, qtd in inventario.items():
            print(f"{item}: {qtd}")

        equipamento = input("Você deseja equipar ou usar algum item do inventário? (sim/não) ")
        if equipamento.lower() == "sim":
            item_escolhido = input("Qual item você deseja usar ou equipar? (poção/bomba/espada/cajado mágico) ")

            if item_escolhido.lower() == "poção" and inventario["poção"] > 0:
                inventario["poção"] -= 1
                HP += HP * 0.20
                print(f"Você usou uma poção e recuperou 20% do HP. Agora seu HP é {HP:.2f}.")
                print("=" * 150)


            elif item_escolhido.lower() == "bomba" and inventario["bomba"] > 0:
                inventario["bomba"] -= 1
                dano_bomba = ogro_hp * 0.40
                dano_aventureiro = HP * 0.10
                ogro_hp -= dano_bomba
                HP -= dano_aventureiro
                print(f"A bomba explode causando {dano_bomba:.2f} de dano ao ogro!")
                print(f"Você também sofre {dano_aventureiro:.2f} de dano, seu HP agora é {HP:.2f}.")
                print("=" * 150)

            elif item_escolhido.lower() == "espada" and inventario["espada"] > 0:
                dano_fisico += dano_fisico * 0.40
                print(f"Você equipou a espada, seu dano físico aumentou para {dano_fisico:.2f}.")
                print("=" * 150)

            elif item_escolhido.lower() == "cajado mágico" and inventario["cajado mágico"] > 0:
                dano_magico += dano_magico * 0.40
                print(f"Você equipou o cajado mágico, seu dano mágico aumentou para {dano_magico:.2f}.")
                print("=" * 150)

            else:
                print("Item não disponível ou quantidade insuficiente.")


    elif escolha == "4":

        if random.random() < 0.30:
            print("Você tenta fugir da batalha. Mas não consegue")
            print("=" * 150)
            print("O ogro ataca com um golpe brutal!")
            print("=" * 150)
            HP -= ogro_dano
            if random.random() < 0.15:
                HP -= ogro_dano * 2
                print("O ogro acertou um golpe crítico! Você sofreu um grande dano adicional!")
                print("=" * 150)
                print(f"O ogro causou {ogro_dano:.2f} de dano em você! Seu HP agora é {HP:.2f}.")
                print("=" * 150)
        else:   
            print("Você decide fugir da batalha! O ogro ruge de raiva enquanto você escapa...")
            break

    else:
        print("Ação inválida! O ogro aproveita sua hesitação para avançar!")
        HP -= ogro_dano