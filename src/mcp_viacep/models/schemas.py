from pydantic import BaseModel, Field


class BuscarCepInput(BaseModel):
    cep: str = Field(min_length=1)


class EnderecoOutput(BaseModel):
    cep: str | None = None
    logradouro: str | None = None
    complemento: str | None = None
    bairro: str | None = None
    localidade: str | None = None
    uf: str | None = None
    ibge: str | None = None
    gia: str | None = None
    ddd: str | None = None
    siafi: str | None = None


class BuscarEnderecoInput(BaseModel):
    uf: str = Field(min_length=2)
    cidade: str = Field(min_length=1)
    logradouro: str = Field(min_length=1)


class BuscarEnderecoOutput(BaseModel):
    resultados: list[EnderecoOutput]
    total: int


class ValidarCepInput(BaseModel):
    cep: str = Field(min_length=1)


class ValidarCepOutput(BaseModel):
    cep_normalizado: str
    formato_valido: bool
    existe: bool


class ErroOutput(BaseModel):
    erro: bool
    mensagem: str
