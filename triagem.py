def calcular_imc(peso_kg: float, altura_m: float) -> float:
    if peso_kg <= 0 or altura_m <= 0:
        return -1.0

    return round(peso_kg / altura_m ** 2, 1)


def classificar_imc(imc: float, verificar_risco: bool = True) -> tuple[str, str]:
    if imc < 18.5:
        classificacao = "Abaixo do peso"
    elif imc < 25.0:
        classificacao = "Peso normal"
    elif imc < 30.0:
        classificacao = "Sobrepeso"
    else:
        classificacao = "Obesidade"

    alerta = "Risco cardiovascular elevado" if verificar_risco and imc >= 30.0 else ""

    return classificacao, alerta


def emitir_ficha(nome: str, idade: int, peso: float, altura: float) -> None:
    imc = calcular_imc(peso, altura)
    classificacao, alerta = classificar_imc(imc)

    print(
        f"{'=' * 36}\n"
        f"{'CLÍNICA VIDA+ — TRIAGEM':^36}\n"
        f"{'=' * 36}\n"
        f"Paciente : {nome}\n"
        f"Idade    : {idade} anos\n"
        f"Peso/Alt : {peso} kg / {altura} m\n"
        f"{'-' * 36}\n"
        f"IMC      : {imc}\n"
        f"Classificação: {classificacao}{'   ' + alerta if alerta else ''}\n"
        f"{'=' * 36}"
    )


def calcular_imc_medio(lista_imcs: list[float]) -> float:
    if not lista_imcs:
        return 0.0

    return round(sum(lista_imcs) / len(lista_imcs), 1)


def contar_classificacoes(lista_imcs: list[float]) -> tuple[int, int, int, int]:
    faixas = ("Abaixo do peso", "Peso normal", "Sobrepeso", "Obesidade")

    classificacoes = [
        classificar_imc(imc, verificar_risco=False)[0]
        for imc in lista_imcs
    ]

    return tuple(classificacoes.count(faixa) for faixa in faixas)


def relatorio_diario_clinica(nome_unidade: str, lista_imcs: list[float]) -> None:
    titulo = f"RELATÓRIO — TURNO: {nome_unidade.upper()}"

    print(f"╔{'═' * 34}╗")
    print(f"║{titulo:^34}║")
    print(f"╠{'═' * 34}╣")

    if not lista_imcs:
        print("  Nenhum paciente triado ainda.")
    else:
        print(f"  Pacientes triados : {len(lista_imcs)}")
        print(f"  IMC médio         : {calcular_imc_medio(lista_imcs)}")
        print("  " + "─" * 31)

        faixas = ("Abaixo do peso", "Peso normal", "Sobrepeso", "Obesidade")
        for faixa, total in zip(faixas, contar_classificacoes(lista_imcs)):
            print(f"  {faixa:<18}: {total}")

    print(f"╚{'═' * 34}╝")


def verificar_pressao(sistolica: int, diastolica: int) -> str:
    if sistolica >= 180 or diastolica >= 120:
        return "Crise Hipertensiva"

    if sistolica >= 140 or diastolica >= 90:
        return "Hipertensão"

    if sistolica >= 130 or diastolica >= 80:
        return "Pressão Elevada"

    return "Normal"


def definir_prioridade(classif_imc: str, classif_pressao: str) -> str:
    if classif_pressao == "Crise Hipertensiva":
        return "URGENTE"

    if classif_imc == "Obesidade" or classif_pressao == "Hipertensão":
        return "Prioritário"

    return "Normal"


def emitir_ficha_completa(
    nome: str,
    idade: int,
    peso: float,
    altura: float,
    sistolica: int,
    diastolica: int,
) -> None:
    imc = calcular_imc(peso, altura)
    classif_imc, alerta = classificar_imc(imc)
    classif_pressao = verificar_pressao(sistolica, diastolica)
    prioridade = definir_prioridade(classif_imc, classif_pressao)

    print(f"{'=' * 36}")
    print(f"{'CLÍNICA VIDA+ — FICHA COMPLETA':^36}")
    print(f"{'=' * 36}")
    print(f"Paciente   : {nome}")
    print(f"Idade      : {idade} anos")
    print(f"IMC        : {imc} — {classif_imc}")

    if alerta:
        print(f"Alerta IMC : {alerta}")

    print(f"Pressão    : {sistolica}/{diastolica} mmHg — {classif_pressao}")
    print(f"{'-' * 36}")
    print(f"PRIORIDADE : {prioridade}")
    print(f"{'=' * 36}")


if __name__ == "__main__":
    print(f"IMC: {calcular_imc(70, 1.75)}")
    print(f"IMC: {calcular_imc(95, 1.70)}")
    print(f"IMC: {calcular_imc(-5, 1.70)}")
    print()

    classif, alerta = classificar_imc(22.9)
    print(f"{classif} {alerta}")

    classif2, alerta2 = classificar_imc(32.9)
    print(f"{classif2} {alerta2}")

    classif3, alerta3 = classificar_imc(27.3, verificar_risco=False)
    print(f"{classif3} {alerta3}")
    print()

    emitir_ficha("Maria Souza", 34, 70, 1.75)
    print()
    emitir_ficha("João Pedro", 45, 95, 1.70)
    print()

    relatorio_diario_clinica("Manhã", [22.9, 32.9, 19.5, 27.3, 24.0, 35.1, 21.0])
    print()
    relatorio_diario_clinica("Tarde", [])
    print()

    emitir_ficha_completa(
        nome="Carlos Andrade",
        idade=58,
        peso=95,
        altura=1.70,
        sistolica=185,
        diastolica=110,
    )
    print()

    emitir_ficha_completa(
        nome="Beatriz Lima",
        idade=29,
        peso=60,
        altura=1.65,
        sistolica=118,
        diastolica=76,
    )

# Trabalho incrivel realizado por Yuri, Bernardo e Guilherme Maia.
# .
