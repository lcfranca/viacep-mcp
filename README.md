# MCP ViaCEP Server

Servidor MCP em Python para consultar a API pública ViaCEP.

## Pré-requisitos

- Python 3.11+
- uv
- Node.js 18+ (para MCP Inspector)

## Instalação

```bash
uv venv
uv sync
```

## Executar o servidor MCP (stdio)

```bash
uv run python -m mcp_viacep.server
```

O processo ficará aguardando entrada via stdin (comportamento esperado do MCP).

## Uso no MCP Inspector

1. Rode o inspector:

   ```bash
   npx @modelcontextprotocol/inspector
   ```

2. Configure a conexão:
   - Command: `uv`
   - Args: `run python -m mcp_viacep.server`
   - Working directory: raiz do projeto

3. Tools disponíveis:
   - `buscar_cep`
   - `buscar_endereco`
   - `validar_cep`

## Exemplos de tools

### buscar_cep

Input:

```json
{"cep": "01310100"}
```

### buscar_endereco

Input:

```json
{"uf": "SP", "cidade": "São Paulo", "logradouro": "Avenida Paulista"}
```

### validar_cep

Input:

```json
{"cep": "01310-100"}
```