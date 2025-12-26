```markdown
# KITE FOR LIFE — App MVP (pronta)

Este repositório contém um protótipo Streamlit que permite carregar e editar uma planilha Excel (.xls/.xlsx/.xlsm) contendo as abas (folhas) da sua avaliação de desempenho.

Principais funcionalidades
- Upload de arquivo Excel (.xls, .xlsx, .xlsm).
- Lista automática de todas as abas encontradas.
- Editor interativo por aba (edição direta, adicionar linha, remover linhas).
- Baixar todas as abas atualizadas em um arquivo .xlsx.

Importante sobre macros (.xlsm)
- Se você enviar um arquivo .xlsm com macros, o app **não executa nem preserva** macros. O download resultante será um arquivo .xlsx sem macros.
- Se for imprescindível preservar macros, eu posso adaptar o app para tentar manter o binário .xlsm, porém isso exige cuidado (manter bytes da seção VBA) e testes. Solicite se precisar.

Como rodar localmente
1. Instale Python 3.9+.
2. (Opcional mas recomendado) Crie um ambiente virtual:
   - python -m venv .venv
   - Linux/Mac: source .venv/bin/activate
   - Windows: .venv\Scripts\activate
3. Instale dependências:
   - pip install -r requirements.txt
4. Execute:
   - streamlit run app.py
5. No navegador que abrir, envie sua planilha e comece a editar.

Rodando com Docker (opcional)
1. Construa a imagem:
   - docker build -t kite-for-life .
2. Rode:
   - docker run -p 8501:8501 kite-for-life
3. Abra http://localhost:8501

O que posso melhorar / adicionar mediante solicitação
- Validações por coluna (ex.: notas 1–5, campos obrigatórios).
- Preservação de macros (.xlsm) sob demanda.
- Autenticação e controle de acesso.
- Integração com banco de dados para histórico/versões.
- Deploy em Streamlit Cloud / Railway / VPS.

Se quiser que eu:
- Preserve macros .xlsm, responda confirmando que preciso implementar essa funcionalidade.
- Adapte validações específicas (me descreva colunas/valores e regras).
- Faça o deploy, diga qual serviço prefere (Streamlit Cloud, Railway, Heroku, Docker no seu VPS).
```