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