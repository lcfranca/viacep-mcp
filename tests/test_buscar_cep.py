import pytest

from mcp_viacep.tools.buscar_cep import buscar_cep


@pytest.mark.asyncio
async def test_buscar_cep_sucesso():
    result = await buscar_cep("01310100")
    assert result.get("erro") is not True
    assert result.get("cep") == "01310-100"


@pytest.mark.asyncio
async def test_buscar_cep_invalido():
    result = await buscar_cep("abc")
    assert result == {"erro": True, "mensagem": "CEP não encontrado ou inválido."}
