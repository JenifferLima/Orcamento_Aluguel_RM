import csv



class OrcamentoAluguel:



    def __init__(self):



        self.aluguel = 0



        self.contrato = 2000



    def calcular(self):



        tipo = input("Tipo de imóvel (apartamento, casa ou estudio): ").lower()



        if tipo == "apartamento":



            self.aluguel = 700



            quartos = int(input("Quantidade de quartos (1 ou 2): "))



            if quartos == 2:



                self.aluguel += 200



            garagem = input("Possui vaga de garagem? (s/n): ").lower()



            if garagem == "s":



                self.aluguel += 300



            criancas = input("Possui crianças? (s/n): ").lower()



            if criancas == "n":



                self.aluguel *= 0.95



        elif tipo == "casa":



            self.aluguel = 900



            quartos = int(input("Quantidade de quartos (1 ou 2): "))



            if quartos == 2:



                self.aluguel += 250



            garagem = input("Possui vaga de garagem? (s/n): ").lower()



            if garagem == "s":



                self.aluguel += 300



        elif tipo == "estudio":



            self.aluguel = 1200



            estacionamento = input(



                "Deseja estacionamento com 2 vagas por R$250? (s/n): "



            ).lower()



            if estacionamento == "s":



                self.aluguel += 250



                extras = int(input("Quantidade de vagas extras: "))



                self.aluguel += extras * 60



        else:



            print("Tipo de imóvel inválido.")



            return



        parcelas = int(input("Parcelar contrato em quantas vezes (1 a 5)? "))



        while parcelas < 1 or parcelas > 5:



            parcelas = int(input("Digite um valor entre 1 e 5: "))



        valor_parcela = self.contrato / parcelas



        print("\n===== ORÇAMENTO =====")



        print(f"Aluguel mensal: R$ {self.aluguel:.2f}")



        print(f"Contrato: R$ {self.contrato:.2f}")



        print(f"{parcelas} parcelas de R$ {valor_parcela:.2f}")



        self.gerar_csv()



    def gerar_csv(self):



        with open("orcamento_anual.csv", "w", newline="", encoding="utf-8") as arquivo:



            escritor = csv.writer(arquivo)



            escritor.writerow(["Mês", "Valor do Aluguel"])



            for mes in range(1, 13):



                escritor.writerow([mes, f"R$ {self.aluguel:.2f}"])



        print("Arquivo CSV gerado com sucesso!")



orcamento = OrcamentoAluguel()



orcamento.calcular()