import pytest

from mcp_viacep.tools.buscar_endereco import buscar_endereco


@pytest.mark.asyncio
async def test_buscar_endereco_sucesso():
    result = await buscar_endereco("SP", "São Paulo", "Avenida Paulista")
    assert "resultados" in result
    assert "total" in result
    assert result["total"] >= 1


@pytest.mark.asyncio
async def test_buscar_endereco_uf_invalida():
    result = await buscar_endereco("S", "São Paulo", "Avenida Paulista")
    assert result == {"erro": True, "mensagem": "UF deve conter exatamente 2 letras."}
