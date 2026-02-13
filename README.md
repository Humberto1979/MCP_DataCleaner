# 🧹 DataCleaner MCP Server

Servidor MCP (Model Context Protocol) para limpeza e tratamento de arquivos CSV com suporte completo à língua portuguesa.

## 📋 Funcionalidades

- ✅ Remove linhas duplicadas
- ✅ Detecta e remove colunas completamente vazias
- ✅ Preenche células vazias com NaN
- ✅ Converte todo texto para minúsculas
- ✅ Suporte completo a caracteres em português (UTF-8)
- ✅ Opção para pular linhas de cabeçalho
- ✅ Relatório detalhado com estatísticas

## 🚀 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/SEU_USUARIO/MCP_Project.git
cd MCP_Project
```

2. Crie e ative o ambiente virtual:
```bash
python -m venv .venv
source .venv/bin/activate  # macOS/Linux
# ou
.venv\Scripts\activate  # Windows
```

3. Instale as dependências:
```bash
pip install mcp pandas numpy
```

## ⚙️ Configuração no Cline

Adicione ao arquivo `cline_mcp_settings.json`:

```json
{
  "mcpServers": {
    "meu-limpador": {
      "command": "/caminho/completo/.venv/bin/python",
      "args": ["/caminho/completo/meu_mcp_server.py"]
    }
  }
}
```

## 📖 Como Usar

Após configurar o servidor MCP no Cline, você pode usar comandos como:

- "Limpe o arquivo dados.csv"
- "Processe o CSV /caminho/para/arquivo.csv"

O servidor irá:
1. Carregar o arquivo
2. Aplicar todas as limpezas automaticamente
3. Salvar como `arquivo_limpo.csv`
4. Retornar um relatório detalhado

## 📊 Exemplo de Saída

```
✅ Arquivo processado com sucesso!

📁 Arquivo original: dados.csv
💾 Arquivo limpo: dados_limpo.csv

📊 Estatísticas:
   • Linhas: 100 → 85 (15 removidas)
   • Colunas: 10 → 8 (2 removidas)
   • Duplicadas removidas: 12
   • Células vazias (NaN): 23

📋 Colunas processadas: nome, idade, cidade, email
```

## 🛠️ Tecnologias

- Python 3.x
- FastMCP (Model Context Protocol)
- Pandas
- NumPy

## 📝 Licença

MIT License

## 👤 Autor

Humberto Sampaio Neto
