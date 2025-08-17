import csv

produtos_dicionario = {}  # Variável que contém uma tabela de produtos com preços
carrinho = {}  # nome do produto e valor
conta = {}  # Recebe "cpf", e como valores, recebe "usuario" e "senha"
contas_com_produtos = {}
teste = {}


class Tabela_Produtos:
    def __init__(self):
        pass

    @classmethod
    def Mostrar_Produtos(cls):
        try:
            with open("produtos.csv", "r", newline="", encoding="utf-8") as produtos:
                leitor = csv.reader(produtos)
                next(leitor)
                for id, nome, preco in leitor:
                    print(f"{nome}:......... R${preco}")
        except ValueError:
            print("Lista de produtos não encontrada")
        except StopIteration:
            print("Lista de produtos não encontrada")

    @classmethod
    def Carrinho(
        cls, pedido, quantos, verificar_conta
    ):  # Adiciona um produto ao carrinho
        teste["conta"] = []
        teste["conta"].append("pedido")
        with open("produtos.csv", "r", encoding="utf-8") as produtos:
            leitor = csv.reader(produtos)
            next(leitor)
            for id, nome, preco in leitor:
                produtos_dicionario[nome] = preco

            valor = float(produtos_dicionario[pedido])

            valor_total = valor * quantos

            carrinho[pedido] = valor_total

    def mostrar_carrinho(self):
        produtos_existentes = []
        precos = []

        if len(carrinho) > 0:
            for _, i in carrinho.items():
                print(f"{_}:... R${i} Unidades: {quantos}")
                produtos_existentes.append(_)
                precos.append(i)
        else:
            print("O carrinho está vázio")

        if len(produtos_existentes) == 0:
            return "Você não tem produtos no carrinho"
        else:
            print(f"Total: {sum(precos)}")

        return produtos_existentes


class Pagamento:
    saldo = 100
    subtotal = []

    def __init__(self):
        pass

    @classmethod
    def total(cls):
        for _, i in carrinho.items():
            cls.subtotal.append(i)

    @classmethod
    def pagar(cls):
        if cls.saldo >= sum(cls.subtotal):
            cls.saldo -= sum(cls.subtotal)

        else:
            print("Saldo Insuficiente")

    @classmethod
    def adicionar_saldo(cls):
        print("O limite para depositar saldo é de: R$ 10")
        adicionar = float(input("Adicione saldo a sua carteira: "))
        if adicionar >= 10:
            cls.saldo += adicionar
        else:
            print("Só é válido, R$10 ou mais para adicionar")

    @classmethod
    def mostrar_saldo(cls):
        return f"Seu saldo é de R$: {cls.saldo}"


class Conta:
    def __init__(self):
        self.cpf_atual = None
        self.cpf_conta = list(conta.keys())

    def criar(self):

        cpf = input("Digite seu CPF: ")

        if cpf not in self.cpf_conta:
            usuario = input("Digite seu nome de usuário: ")
            senha = input("Digite sua senha: ")
            self.cpf_atual = cpf
            conta[self.cpf_atual] = [usuario, senha]
        else:
            print("Já existe uma conta registrada com esse cpf")

    def se_tem_conta(self, cpf_digitado):
        cpfs = list(conta.keys())

        if cpf_digitado in cpfs:
            return "Passou"
        else:
            return "Essa conta não existe"

    def remover_conta(self):
        cpf_remover = input("Para remover uma conta, insira o cpf dela: ")
        senha_remover = input("Digite a senha da conta para confirmar: ")
        senhas = []
        for _, i in conta.items():
            pass

        if (senha_remover in i) and (cpf_remover in _):
            del conta[cpf_remover]
            print("Conta removida com sucesso")

        else:
            print("Senha ou Cpf incorretos!")


adicionar = Pagamento()
produtos = Tabela_Produtos()
logado = False
while True:

    menu = """
    -----------Saint-Commerce-----------

    [A] Adicionar Pedido    [P] Pagar
    [R] Remover Produto     [Ms] Mostrar Saldo Atual
    [Ca] Carrinho           [C] Criar Conta
    [Mp] Mostrar Produtos   [Rc] Remover Conta
    [As] Adicionar Saldo    [L] Logar Conta
    [S] Sair                [Sc] Sair da Conta
                     

    """

    opcao = input(menu)

    if opcao == "A":
        if logado == True:
            try:
                pedido = input("Adicione Seu Produto: ")
                quantos = float(input("Quantas unidades?: "))
                if quantos > 0:
                    produtos.Carrinho(pedido, quantos, verificar_conta)
                else:
                    print("Insira valores maiores do que 0")

            except KeyError:
                print("Esse produto não existe")

            except ValueError:
                print("Insira um número válido")
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "R":
        if logado == True:
            mostrar_carrinho = produtos.mostrar_carrinho()

            if mostrar_carrinho == "Você não tem produtos no carrinho":
                print("Você não tem produtos no carrinho")

            else:
                try:
                    qual = input("Qual produto você deseja remover?: ")
                    del carrinho[qual]
                    print(f"{qual} foi removido do carrinho")

                except KeyError:
                    print("Você não tem esse produto no carrinho")
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "Ca":
        if logado == True:
            produtos.mostrar_carrinho()
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "Mp":
        if logado == True:
            Tabela_Produtos.Mostrar_Produtos()
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "As":
        if logado == True:
            adicionar.adicionar_saldo()
            print(Pagamento.mostrar_saldo())
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "P":
        if logado == True:
            verificando_carrinho = produtos.mostrar_carrinho()

            if verificando_carrinho != "Você não tem produtos no carrinho":
                print(Pagamento.mostrar_saldo())
                verificar = input(
                    "Você deseja realizar o pagamento? (sim/não): "
                ).lower()

            else:
                print("Adicione produtos antes, para poder efetuar um pagaemento")
            try:
                if verificar == "sim":
                    adicionar.total()
                    adicionar.pagar()
                    print(f"Seu saldo agora é de: R$ {adicionar.saldo:2.2f}")
                    adicionar.subtotal.clear()
                    carrinho.clear()

                else:
                    print("Ok, Continue adicionando produtos ao carrinho!")

            except NameError:
                pass
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "Ms":
        if logado == True:
            print(Pagamento.mostrar_saldo())
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "C":
        criar_conta = Conta()
        criar_conta.criar()

    if opcao == "Rc":
        if logado == True:
            try:
                criar_conta.remover_conta()
            except NameError:
                print("Não há contas listadas")
        else:
            print("Entre em uma conta primeiro, para realizar ações no e-commerce.")

    if opcao == "L":
        if logado == False:
            verificar_conta = input(
                "Digite o CPF da sua conta para logar, e fazer suas compras: "
            )
            verifica_conta = Conta()
            existe_conta = verifica_conta.se_tem_conta(verificar_conta)

        if existe_conta == "Passou":
            print("Bem Vindo ao Saint-Commerce, você pode fazer suas compras")
            logado = True
        else:
            print("Essa conta não existe")

    if opcao == "Sc":
        if logado == True:
            logado = False
            print("Você saiu da sua conta")
            carrinho.clear()
        else:
            print("Você não está logado em nenhuma conta.")

    if opcao == "S":
        break
