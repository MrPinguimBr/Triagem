# Triagem Documentação Clinica

“ Sabemos que uma documentação não é necessária para a prova mais queríamos explicar algumas decisões mais específicas que tomamos no código para não ficar confuso / bagunçado, as decisões que tomamos tiveram o objetivo de otimizar e simplificar o código o maximo o possivel cumprindo todos os objetivos espero que o você goste das nossas decisões “


As fichas usam um print só com f-string.,O alinhamento do título usa ^36 no lugar de center.

O alerta e o calcular_imc_medio viraram expressões de uma linha, Em verificar_pressao e definir_prioridade, trocamos elif por return direto em cada condição.

contar_classificacoes eram quatro contadores e uma cadeia de if, Agora a função monta uma lista com as classificações e usa .count() para cada faixa mais continua chamando o classificar_imc.

Em relatorio_diario_clinica as quatro linhas de contagem são impressas por um for com zip.
