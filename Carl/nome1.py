import c as c
import math as math
pi = 3.141592653589793
gravidade = 0
jump = 0.01
jump3 = 1
height = 0
jump2 = input("Digite se vc quer que rode? (digite s para sim) ")
if jump2 == "s":
    jump1 = True
    print(height)
elif jump2 != "s":
    jump1 = False
while jump1 == True:
    jump += jump3
    height = jump - gravidade
    if height <= 0:
        gravidade = 0
        height = 0
        print(height)
        break
    jump3 -= 0.05
    if jump3 <= 0:
        jump3 = 0
        gravidade += 0.3
    print(height)
jump1 = False
print(" ")

# class Pessoa:
#     cpf = ""
#     nome = ""
#     idade = ""

#     def __init__(self, cpf , nome, idade):
#         self.cpf = cpf
#         self.nome = nome
#         self.idade = idade
#     def mostrar_arquivos_pessoa(self):
#         print(self.cpf)
#         print(self.nome)
#         print(self.idade, "\n")

# pessoa1 = Pessoa(f"12321424", "alexandrexo", "23")
# pessoa2 = Pessoa("83957343232", "alexandrexa", "20")
# pessoa3 = Pessoa("010101011109", "alexandreko", "18")

# pessoa1.mostrar_arquivos_pessoa()
# pessoa2.mostrar_arquivos_pessoa()
# pessoa3.mostrar_arquivos_pessoa()

# class Aluno:
#     cpf = ""
#     nome = ""
#     idade = ""
#     notas = []
#     matricula = ""
#     def __init__(self, cpf , nome, idade, notas, matricula):
#         self.cpf = cpf
#         self.nome = nome
#         self.idade = idade
#         self.notas = notas
#         self.matricula = matricula

#     def add_nota(self, nota):
#         self.notas.append(nota)

#     def calc_media(self):
#         soma = 0
#         for nota in self.notas:
#             soma += nota
#         print("media: ", soma/len(self.notas))
#     def mostrar_arquivos_aluno(self):
#         print(self.cpf)
#         print(self.nome)
#         print(self.idade)
#         print(self.notas)
#         print(self.matricula, "\n")

# aluno1 = Aluno("0000000002010", "alex", 113, [10, 8 , 9, 9.5, 2, 1.5, 0.5], 837213)
# aluno2 = Aluno("123123214", "alexander", 11, [1, 0 , 3, .5, 10, 9.5, 8.9], 837213)
# aluno3 = Aluno("1213214", "ana", 13, [10, 8 , 9, 9.5, 8, 7.5, 8.5], 837213)

# alunitos = [aluno1, aluno2, aluno3]
# for aluno in alunitos:
#     aluno.calc_media()
#     aluno.mostrar_arquivos_aluno()

class produtosL:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco
class usuario:
    def __init__(self, nome, id_L, localizacao, senha, email):
        self.nome = nome
        self.id_L = id_L
        self.email = email
        self.localizacao = localizacao
        self.senha = senha
class carrinho:
    def __init__(self, id_L):
        id_C = id_L
        produto_e = 0
        produtos_e_I = []
    def calcfretes(self, distancia, tempo):
        transito = 0
        transito = range(11)
        distancia = 0
        distancia = range(25) + 1
        tempo = distancia * 0.75 + transito * 1.5
        resultado = tempo + distancia
        return resultado
    def add_produto(self, produtosL):
        produto_e += produtosL.preco
        produtos_e_I.append(produtosL.nome)
    def calc_precos(self, produtos_e, resultado):
        self.calcfretes
        precos = produtos_e + resultado
        print(precos)
    def remover_produtos(self, produtosL, produto_e, produtos_e_i):
        print(produtos_e_I)
        remove = int(input("escolha um produto para remover com um numero começando em 1")) - 1
        produtoPR = produtos_e_i[remove]
        produtos_e_i - produtos_e_i[remove]
        produto_e -= produtoPR.preco
produto1 = produtosL("feijao", -0.0)
produto2 = produtosL("xbps5", 999.99)
produto3 = produtosL("feijao da ada", 110)
produto4 = produtosL("linguica", -0.00)
produto5 = produtosL("feijao branco", 99999999999999999999999)
produto6 = produtosL("tinta branca de feijao", 1)
produto7 = produtosL("feijao preto", -999)
produto8 = produtosL("arroz", 1)
produto9 = produtosL("arroz com feijao", 1000)
produto10 = produtosL("GtA", 79.99)
produto11 = produtosL("feijao2", 999999999999999999999999999999999999999999999999999999)
produto12 = produtosL("placa 10 + 9 = 21", 21)
pedido1 = 