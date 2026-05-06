# 💊 Validador de Autenticidade de Medicamentos

**Disciplina:** Computational Thinking with Python  
**Avaliação:** Checkpoint 1 (CP1)

## 🎯 Objetivo do Projeto
Este projeto consiste em um script em Python desenvolvido para verificar a autenticidade de códigos de identificação de medicamentos. O algoritmo valida a entrada do usuário aplicando um rigoroso fluxo de controle baseado em paridade e divisibilidade.

## ⚙️ Regras de Negócio Implementadas
O sistema processa códigos de 4 dígitos e atesta a autenticidade somente se três condições matemáticas forem satisfeitas simultaneamente:
1. **Paridade Global:** O código de identificação deve ser um número ímpar.
2. **Paridade Inicial:** O primeiro dígito que compõe o código deve obrigatoriamente ser ímpar.
3. **Divisibilidade:** A soma dos quatro dígitos que compõem o código deve ser um múltiplo de 3.

## 💻 Código-Fonte

O algoritmo utiliza operações aritméticas de divisão inteira e módulo para extrair e analisar cada casa decimal de forma independente.
```python
codigo = int(input("Digite o código de identificação:"))

primDigit = codigo // 1000
segDigit = (codigo // 100) % 10
terDigit = (codigo % 100) // 10
ultDigit = codigo % 10

if 999 < codigo <= 9999:
    if ultDigit % 2 == 1 and primDigit % 2 == 1:
        if (primDigit + segDigit + terDigit + ultDigit) % 3 == 0:
            print("O medicamento é autêntico.")
        else:
            print("O medicamento NÃO é autêntico.")
    else:
        print("O medicamento NÃO é autêntico.")
else:
    print("O medicamento NÃO é autêntico.")
