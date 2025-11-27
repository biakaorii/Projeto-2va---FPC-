#!/usr/bin/env python3
"""
Projeto 1 - Executável Principal
Executa todas as etapas do projeto de forma automática
"""

import subprocess
import sys
import os


def print_header(title):
    """Imprime um cabeçalho formatado"""
    print("\n" + "=" * 70)
    print(f"  {title}")
    print("=" * 70 + "\n")


def run_script(script_name, description):
    """Executa um script Python e exibe sua saída"""
    print_header(description)
    try:
        result = subprocess.run(
            [sys.executable, script_name],
            capture_output=False,
            text=True,
            check=True
        )
        print("\n✅ Concluído com sucesso!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"\n❌ Erro ao executar {script_name}")
        print(f"Código de erro: {e.returncode}")
        return False
    except FileNotFoundError:
        print(f"\n❌ Arquivo {script_name} não encontrado!")
        return False


def check_files_exist():
    """Verifica se os arquivos necessários existem"""
    required_files = [
        'projeto_1_lista_IDs_busca.txt',
        'projeto_1_lista_IDs_resultado.txt',
        'projeto_1_abordagem1_lista_simples.py',
        'projeto_1_abordagem2_lista_com_indice.py',
        'projeto_1_comparacao_performance.py'
    ]
    
    missing_files = []
    for file in required_files:
        if not os.path.exists(file):
            missing_files.append(file)
    
    return missing_files


def main():
    """Função principal"""
    print_header("🎓 PROJETO 1 - SISTEMA DE BUSCA EM CATÁLOGO DE E-COMMERCE")
    
    print("Verificando arquivos necessários...")
    missing = check_files_exist()
    
    if missing:
        print("\n❌ Arquivos faltando:")
        for file in missing:
            print(f"   - {file}")
        print("\nPor favor, certifique-se de que todos os arquivos estão no diretório.")
        return 1
    
    print("✅ Todos os arquivos necessários encontrados!\n")
    
    # Etapa 1: Executar Abordagem 1
    if not run_script(
        'projeto_1_abordagem1_lista_simples.py',
        'ETAPA 1/3: Lista Encadeada Simples (Busca Sequencial)'
    ):
        return 1
    
    # Etapa 2: Executar Abordagem 2
    if not run_script(
        'projeto_1_abordagem2_lista_com_indice.py',
        'ETAPA 2/3: Lista com Vetor de Índices (Busca Binária)'
    ):
        return 1
    
    # Etapa 3: Gerar comparação
    print_header('ETAPA 3/3: Análise Comparativa e Geração de Gráfico')
    
    # Verificar se matplotlib está disponível
    try:
        import matplotlib
        print("✅ matplotlib encontrado - gerando gráfico...\n")
        if not run_script('projeto_1_comparacao_performance.py', ''):
            return 1
    except ImportError:
        print("⚠️  matplotlib não encontrado")
        print("    Para gerar o gráfico, instale com: pip install matplotlib")
        print("    Pulando geração de gráfico...\n")
    
    # Resumo final
    print_header('📊 RESUMO DOS RESULTADOS')
    
    print("Arquivos gerados:")
    output_files = [
        ('projeto_1_resultado_busca_sequencial.txt', 'Resultados busca sequencial'),
        ('projeto_1_resultado_busca_binaria.txt', 'Resultados busca binária'),
        ('projeto_1_comparacao_performance.png', 'Gráfico de comparação')
    ]
    
    for file, desc in output_files:
        if os.path.exists(file):
            size = os.path.getsize(file)
            print(f"   ✅ {file:<45} ({size:>6} bytes) - {desc}")
        else:
            print(f"   ❌ {file:<45} - {desc}")
    
    print("\nDocumentação:")
    doc_files = [
        ('README.md', 'Visão geral do projeto'),
        ('EXPLICACAO_PROJETO_1.md', 'Explicação detalhada completa')
    ]
    
    for file, desc in doc_files:
        if os.path.exists(file):
            print(f"   📘 {file:<45} - {desc}")
    
    print_header('✅ PROJETO CONCLUÍDO COM SUCESSO!')
    
    print("Para mais detalhes, consulte:")
    print("   📖 README.md - Visão geral e instruções")
    print("   📘 EXPLICACAO_PROJETO_1.md - Documentação completa\n")
    
    return 0


if __name__ == "__main__":
    exit_code = main()
    sys.exit(exit_code)
