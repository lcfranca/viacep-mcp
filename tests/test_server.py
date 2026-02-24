import json

import pytest

from mcp_viacep.server import call_tool


@pytest.mark.asyncio
async def test_call_tool_desconhecida():
    response = await call_tool("tool_inexistente", {})
    payload = json.loads(response[0].text)
    assert payload["erro"] is True
    assert "Tool desconhecida" in payload["mensagem"]


@pytest.mark.asyncio
async def test_call_tool_validacao_parametros():
    response = await call_tool("buscar_cep", {})
    payload = json.loads(response[0].text)
    assert payload["erro"] is True
    assert payload["mensagem"] == "Parâmetros inválidos para a tool."
    assert isinstance(payload["detalhes"], list)
