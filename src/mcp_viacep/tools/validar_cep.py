import re

from mcp_viacep.client.viacep import ViaCEPClient
from mcp_viacep.models.schemas import ValidarCepOutput


def normalizar_cep(cep: str) -> str:
    return re.sub(r"\D", "", cep)


def formato_cep_valido(cep_normalizado: str) -> bool:
    return bool(re.fullmatch(r"\d{8}", cep_normalizado))


async def validar_cep(cep: str) -> dict:
    cep_normalizado = normalizar_cep(cep)
    formato_valido = formato_cep_valido(cep_normalizado)

    if not formato_valido:
        return ValidarCepOutput(
            cep_normalizado=cep_normalizado,
            formato_valido=False,
            existe=False,
        ).model_dump()

    async with ViaCEPClient() as client:
        data = await client.buscar_por_cep(cep_normalizado)
        existe = not data.get("erro", False)

    return ValidarCepOutput(
        cep_normalizado=cep_normalizado,
        formato_valido=True,
        existe=existe,
    ).model_dump()
