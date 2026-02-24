# Roteiro — Requisições MCP e testes no Inspector

Este roteiro mostra como conectar no servidor MCP ViaCEP e validar requests/responses das tools no MCP Inspector.

## 1) Pré-requisitos

- Projeto com dependências instaladas:

```bash
cd /home/subtilizer/viacep-mcp
/home/subtilizer/.local/bin/uv sync
```

- Node.js 18+ instalado.

## 2) Abrir o MCP Inspector

No terminal:

```bash
npx @modelcontextprotocol/inspector
```

O Inspector abre no navegador.

## 3) Configurar conexão (stdio)

Use os valores abaixo na tela de conexão:

- Transport: `stdio`
- Command: `/home/subtilizer/.local/bin/uv`
- Args: `run python -m mcp_viacep.server`
- Working directory: `/home/subtilizer/viacep-mcp`

Alternativa: use o arquivo pronto [docs/inspector-config.json](docs/inspector-config.json).

## 4) Conectar e validar listagem de tools

1. Clique em **Connect**.
2. Confirme que as 3 tools aparecem:
   - `buscar_cep`
   - `buscar_endereco`
   - `validar_cep`

Se não aparecerem, revise `command`, `args` e `cwd`.

## 5) Testar requisições MCP (tools/call)

### 5.1 `buscar_cep` — sucesso

Input:

```json
{
  "cep": "01310100"
}
```

Esperado: objeto com dados da Avenida Paulista (ex.: `cep`, `logradouro`, `bairro`, `localidade`, `uf`).

### 5.2 `buscar_cep` — erro

Input:

```json
{
  "cep": "00000000"
}
```

Esperado:

```json
{
  "erro": true,
  "mensagem": "CEP não encontrado ou inválido."
}
```

### 5.3 `buscar_endereco` — sucesso

Input:

```json
{
  "uf": "SP",
  "cidade": "São Paulo",
  "logradouro": "Paulista"
}
```

Esperado: objeto com `resultados` (lista) e `total` maior que zero.

### 5.4 `validar_cep` — CEP existente

Input:

```json
{
  "cep": "01310-100"
}
```

Esperado:

```json
{
  "cep_normalizado": "01310100",
  "formato_valido": true,
  "existe": true
}
```

### 5.5 `validar_cep` — formato inválido

Input:

```json
{
  "cep": "abc"
}
```

Esperado:

```json
{
  "cep_normalizado": "",
  "formato_valido": false,
  "existe": false
}
```

## 6) O que o Inspector está validando no protocolo MCP

- `initialize`: servidor responde capabilities e metadados.
- `tools/list`: servidor expõe schemas das 3 tools.
- `tools/call`: servidor valida input (Pydantic), consulta ViaCEP e retorna JSON serializado.

## 7) Troubleshooting rápido

- **Erro `uv: command not found`**: use caminho absoluto `/home/subtilizer/.local/bin/uv`.
- **Conectou, mas sem tools**: confirme que o servidor iniciou com `-m mcp_viacep.server`.
- **Resposta vazia/erro de rede**: valide acesso externo para `https://viacep.com.br/ws/`.
- **Quebra de protocolo**: não usar `print()` no servidor (stdout é do JSON-RPC).
