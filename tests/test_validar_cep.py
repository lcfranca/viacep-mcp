import pytest

from mcp_viacep.tools.validar_cep import validar_cep


@pytest.mark.asyncio
async def test_validar_cep_formato_invalido():
    result = await validar_cep("abc")
    assert result["cep_normalizado"] == ""
    assert result["formato_valido"] is False
    assert result["existe"] is False


@pytest.mark.asyncio
async def test_validar_cep_existente():
    result = await validar_cep("01310-100")
    assert result["cep_normalizado"] == "01310100"
    assert result["formato_valido"] is True
    assert result["existe"] is True
