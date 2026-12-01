from src.regras_localeats import quantidade_itens_valida
import pytest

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
