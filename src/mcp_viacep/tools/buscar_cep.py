from mcp_viacep.client.viacep import ViaCEPClient
from mcp_viacep.models.schemas import EnderecoOutput, ErroOutput
from mcp_viacep.tools.validar_cep import formato_cep_valido, normalizar_cep


async def buscar_cep(cep: str) -> dict:
    cep_normalizado = normalizar_cep(cep)
    if not formato_cep_valido(cep_normalizado):
        return ErroOutput(erro=True, mensagem="CEP não encontrado ou inválido.").model_dump()

    async with ViaCEPClient() as client:
        data = await client.buscar_por_cep(cep_normalizado)

    if data.get("erro", False):
        return ErroOutput(erro=True, mensagem="CEP não encontrado ou inválido.").model_dump()

    return EnderecoOutput.model_validate(data).model_dump()
