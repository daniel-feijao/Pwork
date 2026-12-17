# ⏱️ Sistema de Controle de Ponto e Cálculo Salarial

Um módulo simples e leve em Python desenvolvido para registrar o horário de entrada e saída de funcionários e calcular automaticamente o valor proporcional a ser pago pelas horas trabalhadas.

## 📋 Funcionalidades

- **Cadastro de Funcionário:** Armazena nome, cargo/função, salário base e carga horária de referência.
- **Registro de Entrada (`int_time`):** Captura o timestamp exato do início do expediente convertido em horas.
- **Registro de Saída (`out_time`):** Calcula o tempo total trabalhado no turno subtraindo o horário de entrada do horário atual.
- **Cálculo Proporcional (`get_pay`):** Calcula quanto o funcionário deve receber com base nas horas efetivamente trabalhadas em relação à sua meta mensal.

## 🚀 Como Usar

### Pré-requisitos
Este projeto utiliza apenas a biblioteca nativa `time` do Python (versão 3.x), não sendo necessária a instalação de pacotes externos.

### Exemplo Prático

```python
import time
from people import People  
# 1. Cadastrando um funcionário com valores padrão
# Salário padrão: R$ 1.621,00 | Carga horária padrão: 176h (8h/dia * 22 dias)
funcionario1 = People(name="Ana Silva", func="Desenvolvedora")

# Ou cadastrando com valores personalizados:
# funcionario2 = People(name="Carlos Souza", func="Designer", pay=2500.00, par=160.0)

# 2. Registrando a entrada (início do turno)
funcionario1.int_time()
print(f"Ponto de entrada registrado para {funcionario1.name}.")

# Simulando um período de trabalho (ex: 5 segundos para teste)
time.sleep(5)

# 3. Registrando a saída (fim do turno)
funcionario1.out_time()
print(f"Horas trabalhadas: {funcionario1.end_time:.6f}h")

# 4. Calculando o pagamento referente ao período
valor_a_pagar = funcionario1.get_pay()
print(f"Valor a receber: R$ {valor_a_pagar:.2f}")
