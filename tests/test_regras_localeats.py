from src.regras_localeats import quantidade_itens_valida
import pytest
'''
um teste para um comportamento válido ou esperado;
um teste para um limite, comportamento inválido ou situação alternativa.
Os testes deverão:
ser executados com pytest;
possuir nomes que indiquem o comportamento verificado;
utilizar assertions adequadas;
ser independentes;
identificar o integrante responsável.
Exemplo de identificação no código:
# Responsável: Nome do integrante
def test_pedido_atinge_valor_minimo():
	resultado = pedido_atingiu_valor_minimo(30)
	assert resultado is True

'''
# Responsável: Gabriele de Quadros Lapischies
def test_quantidade_itens_valida():
    resultado = quantidade_itens_valida(3)

    assert resultado is True


# Responsável: Gabriele de Quadros Lapischies
def test_quantidade_itens_invalida():
    resultado = quantidade_itens_valida(11)

    assert resultado is False


# Responsável: Gabriele de Quadros Lapischies
def test_quantidade_itens_negativa():
    with pytest.raises(ValueError, match="Quantidade não pode ser negativa"):
        resultado = quantidade_itens_valida(-1)
