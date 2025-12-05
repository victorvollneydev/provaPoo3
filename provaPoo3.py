class ContaBancaria:
    def __init__(self, titular, saldo_inicial=0.0):
        self._titular = titular     
        self._saldo = float(saldo_inicial)

    def depositar(self, valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            print("Valor inválido. Informe um número.")
            return False

        if valor <= 0:
            print("O valor do depósito deve ser maior que zero.")
            return False

        self._saldo += valor
        print(f"Depósito de R$ {valor:.2f} realizado com sucesso.")
        return True

    def sacar(self, valor):
        try:
            valor = float(valor)
        except (TypeError, ValueError):
            print("Valor inválido. Informe um número.")
            return False

        if valor <= 0:
            print("O valor do saque deve ser maior que zero.")
            return False

        if valor > self._saldo:
            print("Saldo insuficiente para realizar o saque.")
            return False

        self._saldo -= valor
        print(f"Saque de R$ {valor:.2f} realizado com sucesso.")
        return True

    def exibir_saldo(self):
        print(f"Titular: {self._titular} — Saldo atual: R$ {self._saldo:.2f}")
        return self._saldo


def menu_conta():
    nome = input("Informe o nome do titular da conta: ").strip() or "Titular"
    conta = ContaBancaria(nome)

    while True:
        print("\nEscolha uma opção:")
        print("1 - Depositar")
        print("2 - Sacar")
        print("3 - Exibir saldo")
        print("4 - Sair")

        opc = input("Opção: ").strip()

        if opc == "1":
            valor = input("Informe o valor que quer depositar: ").strip()
            conta.depositar(valor)

        elif opc == "2":
            valor = input("Informe o valor que quer sacar: ").strip()
            conta.sacar(valor)

        elif opc == "3":
            conta.exibir_saldo()

        elif opc == "4":
            print("Obrigado! Encerrando sessão.")
            break

        else:
            print("Opção inválida. Tente novamente.")


if __name__ == "__main__":
    menu_conta()
