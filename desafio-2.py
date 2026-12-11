print("Bem-vindo(a)! Vamos fazer uma entrevista rapida.")

nome = input("Qual o seu nome? ")
area = input("Qual area você quer aprender? ")
objetivo = input("Qual o seu objetivo da vida? ")
disponibilidade = input("Qual a sua disponibilidade (manhã/tarde/noite)? ")
nivel = input("Qual o seu nivel (iniciante/intermediario/avançado)? ")
hobbies = input("Quais são seus hobbies? ")

print(f"""
=============================
RESUMO DA ENTREVISTA
-----------------------------
Nome: {nome}
Objetivo: {objetivo}
Area de interesse: {area}
Disponibilidade: {disponibilidade}
Nivel: {nivel}
Hobbies: {hobbies}
=============================
Obrigado(a), {nome}! Em breve entraremos em contato.
""")