from mcp.server.fastmcp import FastMCP
import pandas as pd
import numpy as np
import os

# Inicializa o servidor MCP
mcp = FastMCP("DataCleaner")

@mcp.tool()
def limpar_dados_csv(caminho_arquivo: str, pular_linhas: int = 0) -> str:
    """
    Carrega um CSV e aplica limpeza avançada nos dados.
    
    Funcionalidades:
    - Pula linhas de cabeçalho extras
    - Remove colunas completamente vazias
    - Detecta e preenche células vazias com NaN
    - Remove linhas duplicadas
    - Converte texto para minúsculas
    - Suporte a caracteres em português (UTF-8)
    
    Args:
        caminho_arquivo: Caminho completo do arquivo CSV
        pular_linhas: Número de linhas para pular antes do cabeçalho (padrão: 0)
    """
    if not os.path.exists(caminho_arquivo):
        return f"❌ Erro: Arquivo '{caminho_arquivo}' não encontrado."
    
    try:
        # Carrega o CSV com encoding UTF-8 para suportar português
        df = pd.read_csv(
            caminho_arquivo, 
            skiprows=pular_linhas,
            encoding='utf-8',
            na_values=['', ' ', 'NA', 'N/A', 'null', 'NULL', 'none', 'None']
        )
        
        # Estatísticas iniciais
        linhas_iniciais = len(df)
        colunas_iniciais = len(df.columns)
        
        # 1. Converte nomes das colunas para minúsculas
        df.columns = df.columns.str.lower().str.strip()
        
        # 2. Remove colunas completamente vazias
        colunas_antes = df.columns.tolist()
        df = df.dropna(axis=1, how='all')
        colunas_removidas = set(colunas_antes) - set(df.columns)
        
        # 3. Detecta células vazias e substitui por NaN
        df = df.replace(r'^\s*$', np.nan, regex=True)
        
        # 4. Converte todas as colunas de texto para minúsculas
        for col in df.columns:
            if df[col].dtype == 'object':  # Apenas colunas de texto
                df[col] = df[col].apply(
                    lambda x: str(x).lower().strip() if pd.notna(x) else np.nan
                )
        
        # 5. Remove linhas duplicadas
        duplicadas_antes = df.duplicated().sum()
        df = df.drop_duplicates()
        
        # Estatísticas finais
        linhas_finais = len(df)
        colunas_finais = len(df.columns)
        celulas_vazias = df.isna().sum().sum()
        
        # 6. Salva o arquivo limpo
        nome_base = os.path.splitext(caminho_arquivo)[0]
        extensao = os.path.splitext(caminho_arquivo)[1]
        novo_nome = f"{nome_base}_limpo{extensao}"
        
        df.to_csv(novo_nome, index=False, encoding='utf-8')
        
        # Relatório detalhado
        relatorio = f"""
✅ Arquivo processado com sucesso!

📁 Arquivo original: {os.path.basename(caminho_arquivo)}
💾 Arquivo limpo: {os.path.basename(novo_nome)}

📊 Estatísticas:
   • Linhas: {linhas_iniciais} → {linhas_finais} ({linhas_iniciais - linhas_finais} removidas)
   • Colunas: {colunas_iniciais} → {colunas_finais} ({colunas_iniciais - colunas_finais} removidas)
   • Duplicadas removidas: {duplicadas_antes}
   • Células vazias (NaN): {celulas_vazias}

📋 Colunas processadas: {', '.join(df.columns)}
"""
        
        if colunas_removidas:
            relatorio += f"\n🗑️  Colunas removidas (vazias): {', '.join(colunas_removidas)}"
        
        return relatorio.strip()
        
    except Exception as e:
        return f"❌ Erro ao processar arquivo: {str(e)}"

if __name__ == "__main__":
    mcp.run()