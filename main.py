from Imoveis import Apartamento, Casa, Estudio
import csv

def main ():
    print("Bem vindo(a) a imobiliária R.M!")
    print("Iremos realizar o orçamento do seu aluguel")

    print("Qual imovel você deseja? | 1 - Apartamento, 2 - Casa, 3 - Estudio")
    tipo = input("Digite aqui a sua opção:")
    valor_mensal = 0
    imovel_calculado = False


    if tipo == "1":
        print("Opção desejada - Apartamento")
        quartos_str = input("Quantidade de quartos (1 ou 2) ? ")
        garagem_str = input("Deseja vaga de garagem? (S/N) ")
        crianca_str = input("Tem criança (S/N)? ")

        quartos_int = int(quartos_str)
        garagem_bool = True if garagem_str.upper() == "S" else False
        criancas_bool = True if crianca_str.upper() == "S" else False

        meu_apto = Apartamento(quant_quartos= quartos_int,
                                vaga_garagem=garagem_bool,
                                tem_crianca=criancas_bool)

        valor_mensal = meu_apto.calcular_aluguel_mensal()
        imovel_calculado = True

    elif tipo == "2":
        print("Opção desejada - Casa")
        quartos_str = input("Quantidade de quartos (1 ou 2) ? ")
        garagem_str = input("Deseja vaga de garagem? (S/N) ")

        quartos_int = int(quartos_str)
        garagem_bool = True if garagem_str.upper() == "S" else False

        minha_casa = Casa (quant_quartos=quartos_int,
                           vaga_garagem=garagem_bool)

        valor_mensal = minha_casa.calcular_aluguel_mensal()
        imovel_calculado = True

    elif tipo == "3":
        print("Opção desejada - Estudio")
        vagas_str = input("Quantas vagas de estacionamento você deseja?")
        vagas_int = int(vagas_str)

        meu_estudio = Estudio(vaga_estacionamento=vagas_int)

        valor_mensal = meu_estudio.calcular_aluguel_mensal()
        imovel_calculado = True

    else:
        print("Opção inválida, Por favor selecione uma das opções | 1 - Apartamento, 2 - Casa, 3 - Estudio")

    if imovel_calculado:

        print("--- Orçamento final ---")
        print(f"O seu orçamento final ficou no valor de R$: {valor_mensal:.2f}")
        print(f"Taxa do contrato: R$ 2000.00 (parcelado em até 5x)")

        gerar_csv = input("Deseja gerar o arquivo .cvs com as 12 parcelas? (S/N)")
        if gerar_csv.upper() == "S":
            try:
                with open("orcamento_12_parcelas.csv", "w", newline="") as arquivo_csv:
                    escritor = csv.writer(arquivo_csv)
                    escritor.writerow(["Mês", "Valor"])
                    for mes in range(1, 13):
                        escritor.writerow([f"Mês {mes}", f"{valor_mensal:.2f}"])

                    print("Arquivo 'orcamento_12_parcelas.csv' gerado com sucesso!")
                    print("Verifique a pasta do projeto.")

            except Exception as e:
                print(f"Ocorreu um erro ao gerar o CSV: {e}")
                print("Verifique a pasta do seu projeto.")

if __name__ == "__main__":
    main()