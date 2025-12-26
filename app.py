import streamlit as st
import pandas as pd
from io import BytesIO
from datetime import datetime
import os

st.set_page_config(page_title="KITE FOR LIFE — Avaliação", layout="wide")
st.title("KITE FOR LIFE — Avaliação de Desempenho (MVP Pronta)")

st.write(
    "Carregue sua planilha Excel (.xls, .xlsx, .xlsm). Todas as abas serão listadas e podem ser editadas. "
    "**Observação:** macros em .xlsm NÃO são preservadas por segurança — o arquivo será exportado como .xlsx."
)

uploaded = st.file_uploader("Envie a planilha Excel (.xls, .xlsx, .xlsm)", type=["xls", "xlsx", "xlsm"])

def to_excel_bytes(sheets_dict):
    """
    Serializa dicionário de dataframes para um arquivo .xlsx em memória e retorna BytesIO.
    """
    output = BytesIO()
    with pd.ExcelWriter(output, engine="openpyxl") as writer:
        for name, df in sheets_dict.items():
            safe_name = str(name)[:31]  # limites do Excel para nome de aba
            df.to_excel(writer, sheet_name=safe_name, index=False)
        writer.save()
    output.seek(0)
    return output

def read_all_sheets(uploaded_file):
    # pandas lerá .xls, .xlsx, .xlsm; para .xls antigo pode precisar de xlrd instalado
    try:
        sheets = pd.read_excel(uploaded_file, sheet_name=None)
        return sheets
    except Exception as e:
        st.error(f"Erro ao ler a planilha: {e}")
        return None

if uploaded:
    original_name = uploaded.name if hasattr(uploaded, "name") else ""
    is_xlsm = original_name.lower().endswith(".xlsm")
    if is_xlsm:
        st.warning(
            "Você carregou um arquivo .xlsm (com macros). O app **não executa nem preserva macros**. "
            "As alterações serão exportadas para .xlsx. Se precisar preservar macros, peça que eu implemente essa opção."
        )

    all_sheets = read_all_sheets(uploaded)
    if all_sheets is None:
        st.stop()

    sheet_names = list(all_sheets.keys())
    st.sidebar.subheader("Folhas (abas) encontradas")
    sheet = st.sidebar.selectbox("Selecione a aba para visualizar/editar", sheet_names)

    # Copiar para evitar alterar original indesejadamente
    df = all_sheets[sheet].copy()

    st.subheader(f"Aba: {sheet} — Visualização e edição")
    st.markdown("Use o editor para editar células diretamente. Quando terminar, clique em 'Salvar alterações'.")

    # Editor interativo (compatível com várias versões do Streamlit)
    editor_supported = hasattr(st, "data_editor") or hasattr(st, "experimental_data_editor")
    edited_df = None
    if editor_supported:
        try:
            if hasattr(st, "data_editor"):
                edited_df = st.data_editor(df, num_rows="dynamic", use_container_width=True)
            else:
                edited_df = st.experimental_data_editor(df, num_rows="dynamic", use_container_width=True)
        except Exception:
            st.warning("Não foi possível abrir o editor interativo da sua versão do Streamlit. Mostrando tabela apenas.")
            st.dataframe(df)
            edited_df = None
    else:
        st.dataframe(df)

    col1, col2, col3 = st.columns([1, 1, 2])

    with col1:
        if st.button("Salvar alterações"):
            if edited_df is not None:
                all_sheets[sheet] = edited_df
                st.success("Alterações salvas em memória. Não se esqueça de baixar o arquivo para persistir.")
            else:
                st.warning("Nenhuma edição detectada no editor para salvar.")

    with col2:
        if st.button("Adicionar linha vazia"):
            empty = {c: pd.NA for c in df.columns}
            all_sheets[sheet] = pd.concat([all_sheets[sheet], pd.DataFrame([empty])], ignore_index=True)
            st.experimental_rerun()

    # Remoção de linhas: mostrar índices para seleção
    with st.expander("Remover linhas (selecione índices)"):
        if not all_sheets[sheet].empty:
            index_list = list(map(str, all_sheets[sheet].index.tolist()))
            to_remove = st.multiselect("Escolha os índices (linhas) para remover", index_list)
            if st.button("Remover selecionadas"):
                if to_remove:
                    idx_int = [int(i) for i in to_remove]
                    new_df = all_sheets[sheet].drop(index=idx_int).reset_index(drop=True)
                    all_sheets[sheet] = new_df
                    st.success(f"Removidas linhas: {', '.join(to_remove)}")
                    st.experimental_rerun()
                else:
                    st.info("Nenhuma linha selecionada para remoção.")
        else:
            st.info("Aba vazia — nada para remover.")

    with col3:
        st.write("Download da planilha com todas as abas atualizadas:")
        bytes_io = to_excel_bytes(all_sheets)
        now = datetime.now().strftime("%Y%m%d_%H%M%S")
        suggested_name = f"kite_for_life_atualizado_{now}.xlsx"
        st.download_button(
            label="Baixar Excel (.xlsx)",
            data=bytes_io,
            file_name=suggested_name,
            mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
        )

    st.markdown("---")
    st.subheader("Pré-visualização das demais abas")
    for name, sheet_df in all_sheets.items():
        if name == sheet:
            continue
        with st.expander(f"{name} — {sheet_df.shape[0]} linhas x {sheet_df.shape[1]} colunas"):
            st.dataframe(sheet_df)

else:
    st.info("Envie sua planilha Excel no uploader acima para começar. Se quiser testar sem arquivo, clique em 'Carregar exemplo'.")
    if st.button("Carregar exemplo"):
        example = {
            "Menu": pd.DataFrame({"PROJETO": ["KITE FOR LIFE"], "Ano": [2025]}),
            "Colaboradores": pd.DataFrame({
                "ID": [1, 2],
                "Nome": ["Ana", "Bruno"],
                "Departamento": ["Vendas", "Suporte"],
                "Nota": [4, 3],
                "Observacoes": ["Excelente", "Precisa melhorar"]
            }),
            "Avaliacoes": pd.DataFrame({
                "ID": [1, 2],
                "Competencia": ["Atendimento", "Produtividade"],
                "Pontuacao": [5, 3],
                "Comentarios": ["Muito bom", "Abaixo da média"]
            })
        }
        bytes_io = to_excel_bytes(example)
        st.download_button("Baixar planilha de exemplo", bytes_io, "kite_for_life_exemplo.xlsx",
                           "application/vnd.openxmlformats-officedocument.spreadsheetml.sheet")
        st.info("Baixe o exemplo e reenvie-o via uploader para testar o editor com dados reais.")