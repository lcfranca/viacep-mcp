import re
from urllib.parse import quote

import httpx


class ViaCEPClient:
    def __init__(self, client: httpx.AsyncClient | None = None, timeout: float = 10.0) -> None:
        self._external_client = client is not None
        self.client = client or httpx.AsyncClient(
            base_url="https://viacep.com.br",
            timeout=timeout,
            follow_redirects=True,
            headers={"User-Agent": "mcp-viacep/0.1.0"},
        )

    async def __aenter__(self) -> "ViaCEPClient":
        return self

    async def __aexit__(self, exc_type, exc, tb) -> None:
        await self.aclose()

    async def aclose(self) -> None:
        if not self._external_client:
            await self.client.aclose()

    @staticmethod
    def normalizar_cep(cep: str) -> str:
        return re.sub(r"\D", "", cep)

    async def buscar_por_cep(self, cep: str) -> dict:
        cep_normalizado = self.normalizar_cep(cep)
        if not re.fullmatch(r"\d{8}", cep_normalizado):
            raise ValueError("CEP deve conter exatamente 8 dígitos numéricos.")

        try:
            response = await self.client.get(f"/ws/{cep_normalizado}/json/")
        except httpx.HTTPError:
            return {"erro": True}

        if response.status_code != 200:
            return {"erro": True}

        try:
            data = response.json()
        except ValueError:
            return {"erro": True}

        if isinstance(data, dict) and "erro" in data:
            data["erro"] = str(data["erro"]).lower() == "true"
        return data if isinstance(data, dict) else {"erro": True}

    async def buscar_por_endereco(self, uf: str, cidade: str, logradouro: str) -> list[dict]:
        uf_normalizado = uf.strip().upper()
        cidade_encoded = quote(cidade.strip(), safe="")
        logradouro_encoded = quote(logradouro.strip(), safe="")

        try:
            response = await self.client.get(
                f"/ws/{uf_normalizado}/{cidade_encoded}/{logradouro_encoded}/json/"
            )
        except httpx.HTTPError:
            return []

        if response.status_code != 200:
            return []

        try:
            data = response.json()
        except ValueError:
            return []

        return data if isinstance(data, list) else []
