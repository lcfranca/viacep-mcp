import pytest

from mcp_viacep.client.viacep import ViaCEPClient


@pytest.mark.asyncio
async def test_buscar_por_cep_valido_real():
    async with ViaCEPClient() as client:
        data = await client.buscar_por_cep("01310100")
    assert data.get("erro") is not True
    assert data.get("cep") == "01310-100"


@pytest.mark.asyncio
async def test_buscar_por_cep_invalido_real():
    async with ViaCEPClient() as client:
        data = await client.buscar_por_cep("00000000")
    assert data.get("erro") is True


@pytest.mark.asyncio
async def test_buscar_por_cep_com_hifen_real():
    async with ViaCEPClient() as client:
        data = await client.buscar_por_cep("01310-100")
    assert data.get("erro") is not True
    assert data.get("cep") == "01310-100"


@pytest.mark.asyncio
async def test_buscar_por_endereco_real():
    async with ViaCEPClient() as client:
        data = await client.buscar_por_endereco("SP", "São Paulo", "Paulista")
    assert isinstance(data, list)
    assert len(data) >= 1
    assert any(item.get("localidade") == "São Paulo" for item in data)
