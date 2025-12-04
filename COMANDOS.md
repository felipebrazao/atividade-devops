# 🚀 Comandos Rápidos - Qualidade de Software

## Instalação Inicial
```bash
pip install -r requirements.txt
```

## Análise de Código (Linting)

### Flake8
```bash
# Verificação completa
python -m flake8 .

# Com contadores e estatísticas
python -m flake8 . --count --statistics

# Arquivo específico
python -m flake8 app.py
```

### Pylint
```bash
# Análise completa
python -m pylint *.py

# Com formato de saída
python -m pylint *.py --output-format=colorized
```

### Black (Formatação)
```bash
# Formatar todos os arquivos
python -m black .

# Apenas verificar (não modifica)
python -m black --check .

# Ver diferenças
python -m black --check --diff .
```

## Testes

### Executar Testes
```bash
# Todos os testes
python -m pytest tests/

# Verbose (detalhado)
python -m pytest tests/ -v

# Muito verbose
python -m pytest tests/ -vv

# Com cobertura
python -m pytest tests/ --cov=.

# Com cobertura e relatório HTML
python -m pytest tests/ --cov=. --cov-report=html

# Com cobertura mostrando linhas não testadas
python -m pytest tests/ --cov=. --cov-report=term-missing
```

### Testes Específicos
```bash
# Por arquivo
python -m pytest tests/test_produto_manager.py

# Por classe
python -m pytest tests/test_produto_manager.py::TestProdutoManager

# Por teste específico
python -m pytest tests/test_produto_manager.py::TestProdutoManager::test_adicionar_produto_valido

# Com palavra-chave
python -m pytest tests/ -k "adicionar"
```

### Relatório de Cobertura
```bash
# Gerar e abrir relatório HTML
python -m pytest tests/ --cov=. --cov-report=html
start htmlcov/index.html  # Windows
```

## Workflow Completo (Antes de Commit)

```bash
# 1. Formatar código
python -m black .

# 2. Verificar linting
python -m flake8 . --count --statistics

# 3. Executar testes com cobertura
python -m pytest tests/ -v --cov=. --cov-report=term-missing

# 4. (Opcional) Análise com Pylint
python -m pylint *.py
```

## Limpeza

```bash
# Limpar cache do pytest
python -m pytest --cache-clear

# Remover arquivos de cobertura
rm -rf htmlcov/ .coverage coverage.xml  # Linux/Mac
Remove-Item -Recurse -Force htmlcov, .coverage, coverage.xml  # PowerShell

# Remover __pycache__
Remove-Item -Recurse -Force __pycache__, tests/__pycache__  # PowerShell
```

## Debug de Testes

```bash
# Com output completo (print statements)
python -m pytest tests/ -v -s

# Parar no primeiro erro
python -m pytest tests/ -x

# Parar após N falhas
python -m pytest tests/ --maxfail=2

# Mostrar traceback completo
python -m pytest tests/ --tb=long

# Mostrar apenas resumo
python -m pytest tests/ --tb=short
```

## CI/CD Pipeline

```bash
# Ver status do GitHub Actions
# Acesse: https://github.com/{seu-usuario}/{seu-repo}/actions

# Simular pipeline localmente (na ordem)
python -m black .
python -m flake8 . --count --statistics
python -m pylint *.py
python -m pytest tests/ -v --cov=. --cov-report=html
```

## Resultados Esperados

✅ **Flake8:** 0 erros  
✅ **Testes:** 41/41 passando  
✅ **Cobertura:** 79%+ do código  
✅ **Black:** 100% formatado  

## Atalhos Úteis

```bash
# Tudo em um comando (Formatação + Linting + Testes)
python -m black . ; python -m flake8 . ; python -m pytest tests/ -v

# Windows PowerShell (usar ; ao invés de &&)
python -m black . ; python -m flake8 . ; python -m pytest tests/ -v --cov=.
```
