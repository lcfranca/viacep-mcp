import asyncio
import json
import sys
from typing import Any

from mcp.server import Server
from mcp.server.stdio import stdio_server
from mcp.types import TextContent, Tool
from pydantic import ValidationError

from mcp_viacep.models.schemas import BuscarCepInput, BuscarEnderecoInput, ValidarCepInput
from mcp_viacep.tools.buscar_cep import buscar_cep
from mcp_viacep.tools.buscar_endereco import buscar_endereco
from mcp_viacep.tools.validar_cep import validar_cep

server = Server("mcp-viacep")


@server.list_tools()
async def list_tools() -> list[Tool]:
    return [
        Tool(
            name="buscar_cep",
            description="Busca todos os dados de um CEP na API ViaCEP.",
            inputSchema=BuscarCepInput.model_json_schema(),
        ),
        Tool(
            name="buscar_endereco",
            description="Busca CEPs a partir de UF, cidade e logradouro.",
            inputSchema=BuscarEnderecoInput.model_json_schema(),
        ),
        Tool(
            name="validar_cep",
            description="Valida formato e existência de um CEP.",
            inputSchema=ValidarCepInput.model_json_schema(),
        ),
    ]


@server.call_tool()
async def call_tool(name: str, arguments: dict[str, Any] | None) -> list[TextContent]:
    payload_args = arguments or {}

    try:
        if name == "buscar_cep":
            payload = BuscarCepInput.model_validate(payload_args)
            result = await buscar_cep(payload.cep)
        elif name == "buscar_endereco":
            payload = BuscarEnderecoInput.model_validate(payload_args)
            result = await buscar_endereco(payload.uf, payload.cidade, payload.logradouro)
        elif name == "validar_cep":
            payload = ValidarCepInput.model_validate(payload_args)
            result = await validar_cep(payload.cep)
        else:
            result = {"erro": True, "mensagem": f"Tool desconhecida: {name}"}
    except ValidationError as exc:
        result = {
            "erro": True,
            "mensagem": "Parâmetros inválidos para a tool.",
            "detalhes": exc.errors(),
        }
    except Exception as exc:
        print(f"Erro inesperado na tool {name}: {exc}", file=sys.stderr)
        result = {"erro": True, "mensagem": "Erro interno ao executar a tool."}

    return [TextContent(type="text", text=json.dumps(result, ensure_ascii=False))]


async def _main() -> None:
    async with stdio_server() as (read_stream, write_stream):
        await server.run(
            read_stream,
            write_stream,
            server.create_initialization_options(),
        )


def main() -> None:
    asyncio.run(_main())


if __name__ == "__main__":
    main()
