# Nome: André Alves 2º DS - A  RM:25143


class veiculo ():
    def __init__(self, modelo, ano, preco):
        self.modelo = modelo
        self.ano = ano
        self.preco = preco

    def retornar_imposto(self):
        imposto = self.preco/100 * 10
        return f"O imposto a ser pago pelo veículo é de R${imposto}"


class Carro (veiculo):
    def __init__(self, modelo, ano, marca, preco):
        super().__init__(modelo, ano, preco)
        self.marca = marca

    def retornar_desconto(self):
        desconto = self.preco/100 * 5
        return f"O desconto que será ofertado no carro é de R${desconto}"


class Moto (veiculo):
    def __init__(self, modelo, ano, cilindrada, preco):
        super(). __init__(modelo, ano, preco)
        self.cilindrada = cilindrada

    def retornar_imposto(self):
        imposto = self.preco/100 * 5
        return f"O imposto a ser pago pela moto será de R${imposto}"


Carro1 = Carro("Tiguan", 2018, "Volkswagen", 110000)
Moto1 = Moto("BMW S1000RR", 2026, 1000, 140000)

print(Carro1.retornar_imposto())
print(Carro1.retornar_desconto())
print()
print(Moto1.retornar_imposto())
