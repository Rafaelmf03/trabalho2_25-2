# projeto_logistica

Projeto exemplo de sistema de logística usando OOP em Python.
Inclui:
- Estratégias de frete (aéreo, rodoviário, marítimo) — Strategy pattern
- Factory para seleção de estratégia
- CLI com argparse
- Cálculo de distância entre capitais brasileiras (Haversine)
- Persistência em MySQL (repositório simples)

Instalação:
1. criar venv: python -m venv venv
2. ativar venv
3. pip install -r requirements.txt
4. configurar projeto_logistica/banco/conexao_mysql.py com credenciais

Uso:
```bash
python -m projeto_logistica.main --origem "São Paulo" --destino "Rio de Janeiro" --peso 10 --salvar