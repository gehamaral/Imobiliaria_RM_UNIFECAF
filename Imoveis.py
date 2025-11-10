class Apartamento :
    def __init__(self, quant_quartos,tem_crianca, vaga_garagem,) :
        self.quartos = quant_quartos
        self.crianca = tem_crianca
        self.garagem = vaga_garagem
        self.valor_base = 700

    def calcular_aluguel_mensal(self):

        valor_final_mensal = self.valor_base

        if self.quartos == 2:
            valor_final_mensal += 200

        if self.garagem == True:
            valor_final_mensal += 300

        if self.crianca == False:
            desconto = valor_final_mensal * 0.05
            valor_final_mensal -= desconto
        return (valor_final_mensal)



class Casa :
    def __init__(self, quant_quartos, vaga_garagem, ) :
        self.quartos = quant_quartos
        self.garagem = vaga_garagem
        self.valor_base = 900

    def calcular_aluguel_mensal(self):
        valor_final_mensal = self.valor_base

        if self.quartos == 2:
            valor_final_mensal += 250

        if self.garagem == True:
            valor_final_mensal += 300

        return (valor_final_mensal)

class Estudio :
    def __init__(self, vaga_estacionamento) :
        self.estacionamento = vaga_estacionamento
        self.valor_base = 1200
        self.vaga_extra = 60

    def calcular_aluguel_mensal(self):
        valor_final_mensal = self.valor_base

        if 1 <= self.estacionamento <= 2:
            valor_final_mensal += 250

        elif self.estacionamento > 2:
            valor_final_mensal += 250
            vagas_extras = self.estacionamento - 2
            valor_final_mensal += (vagas_extras * self.vaga_extra)

            return valor_final_mensal

