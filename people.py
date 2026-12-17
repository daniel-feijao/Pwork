#modulo de criação de um funcionário com nome, função, o pagamento, e o parametro do pagamento
import time
class People:
    """classe que cria um funcionario com nome, função, o pagamento, e o parametro do pagamento"""
    def __init__(self, name, func='', pay=1621.00, par=8.00*22):
        self.name = name
        self.func = func
        #valor do pagamento segundo o parametro, caso padrão 1 salário
        self.pay = pay
        #condição para o pagamento completo, caso padrão: 8 horas por dia durante 22 dias
        #parametro deve estar em horas
        self.par = par

    def int_time(self):
        #define o horario de chegada do funcionario
        self.now_time = time.time()/(60**2)

    def out_time(self):
        #define o horario de encerramento das suas atividades
        self.end_time = time.time()/(60**2) - self.now_time

    def get_pay(self):
        #calcula o valo que deve ser pago por aquele periodo de trabalho
        return (self.end_time * self.pay)/self.par

    def __str__(self):
        return self.name
