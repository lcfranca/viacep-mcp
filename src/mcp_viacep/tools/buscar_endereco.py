from mcp_viacep.client.viacep import ViaCEPClient
from mcp_viacep.models.schemas import BuscarEnderecoOutput, EnderecoOutput, ErroOutput


async def buscar_endereco(uf: str, cidade: str, logradouro: str) -> dict:
    uf_normalizado = uf.strip().upper()
    cidade_normalizada = cidade.strip()
    logradouro_normalizado = logradouro.strip()

    if len(uf_normalizado) != 2 or not uf_normalizado.isalpha():
        return ErroOutput(erro=True, mensagem="UF deve conter exatamente 2 letras.").model_dump()
    if len(cidade_normalizada) < 3:
        return ErroOutput(
            erro=True,
            mensagem="Cidade deve conter ao menos 3 caracteres.",
        ).model_dump()
    if len(logradouro_normalizado) < 3:
        return ErroOutput(
            erro=True,
            mensagem="Logradouro deve conter ao menos 3 caracteres.",
        ).model_dump()

    async with ViaCEPClient() as client:
        data = await client.buscar_por_endereco(
            uf=uf_normalizado,
            cidade=cidade_normalizada,
            logradouro=logradouro_normalizado,
        )

    resultados = [EnderecoOutput.model_validate(item) for item in data]
    return BuscarEnderecoOutput(resultados=resultados, total=len(resultados)).model_dump()
