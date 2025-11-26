class objetoRecebeu:

    def __init__(self):
        self.nome = "Zaza"
        self.participantes = [1, 2, 3]

obj = objetoRecebeu()

objDoUpdate = {}

# checa se tem o atributo 'nome'
if hasattr(obj, "nome"):
    # se tiver, roda esse código
    objDoUpdate['nome'] = obj.nome

# checa se tem o atributo 'participante'
# hasatrr(nome do objeto que vai ser checado, o atributo que estamos procurando)
if hasattr(obj, "participantes"):
    objDoUpdate['participantes'] = obj.participantes

print(objDoUpdate)

'''
objUpdate = {}

if 'nome' in objetoRecebeu:
    objUpdate['nome'] = objetoRecebeu['nome']

if 'idade' in objetoRecebeu:
    objUpdate['idade'] = objetoRecebeu['idade']

if 'altura' in objetoRecebeu:
    objUpdate['altura'] = objetoRecebeu['altura']

print(objUpdate)
'''