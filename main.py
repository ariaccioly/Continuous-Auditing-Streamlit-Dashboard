import streamlit as st
import pandas as pd
import plotly.express as px

# ================================
# CONFIGURAÇÃO DO TEMA – CORES
# ================================
COLOR_PINK = "#FF0080"
COLOR_BLACK = "#000000"
COLOR_GRAY = "#F5F5F5"

st.set_page_config(
    page_title="Auditoria Contínua – Dashboard",
    layout="wide",
)

# ================================
# ESTILO PERSONALIZADO
# ================================
st.markdown(f"""
    <style>
        .main {{
            background-color: {COLOR_GRAY};
        }}
        .title {{
            color: {COLOR_PINK};
            font-weight: 700;
            font-size: 40px;
        }}
        .subtitle {{
            color: {COLOR_BLACK};
            font-weight: 600;
            font-size: 22px;
        }}
        .metric-card {{
            padding: 18px;
            background: white;
            border-radius: 12px;
            border-left: 8px solid {COLOR_PINK};
            box-shadow: 2px 2px 10px rgba(0,0,0,0.06);
        }}
    </style>
""", unsafe_allow_html=True)

# ================================
# TÍTULO DO DASHBOARD
# ================================
st.markdown("<h1 class='title'>Auditoria Contínua – Dashboard</h1>", unsafe_allow_html=True)
st.write("Monitoramento automatizado com indicadores, gráficos e itens identificados.")

# ================================
# DADOS DUMMY (SUBSTITUIR DEPOIS)
# ================================

# Tendência geral de achados
df_trend = pd.DataFrame({
    "Semana": ["S1", "S2", "S3", "S4", "S5"],
    "Achados": [12, 18, 22, 19, 23],
    "Alertas_Criticos": [2, 3, 3, 4, 4],
})

# Achados detalhados
df_achados = pd.DataFrame({
    "ID": ["A-001", "A-002", "A-003", "A-004", "A-005", "A-006"],
    "Processo": ["Compra", "Compra", "Acesso", "Financeiro", "Financeiro", "Estoque"],
    "Descrição": [
        "Transação acima do limite sem aprovação",
        "Fornecedor sem cadastro completo",
        "Acesso indevido ao sistema crítico",
        "Parametro divergente no processo de conciliação",
        "Lançamento manual sem evidência",
        "Diferença entre estoque físico e contábil"
    ],
    "Criticidade": ["Alta", "Média", "Alta", "Média", "Alta", "Baixa"],
    "Status": ["Aberto", "Em análise", "Aberto", "Resolvido", "Aberto", "Em análise"],
    "Responsável": ["User1", "User2", "User3", "User1", "User2", "User4"]
})

# Alertas críticos
df_alertas_criticos = df_achados[df_achados["Criticidade"] == "Alta"].copy()
df_alertas_criticos["Dias_em_aberto"] = [15, 32, 7]  # dummy

# SLA de tratativa
df_sla = pd.DataFrame({
    "ID": ["A-001", "A-002", "A-003", "A-004", "A-005", "A-006"],
    "Processo": df_achados["Processo"],
    "Criticidade": df_achados["Criticidade"],
    "Status": df_achados["Status"],
    "Dias_em_aberto": [15, 10, 7, 2, 25, 12]
})

# Controles monitorados
df_controles = pd.DataFrame({
    "Controle": [
        "Limite de aprovação de compras",
        "Cadastro de fornecedores",
        "Segregação de funções",
        "Acesso a sistemas críticos",
        "Conciliação financeira",
    ],
    "Tipo": ["Preventivo", "Preventivo", "Detectivo", "Preventivo", "Detectivo"],
    "Processo": ["Compra", "Compra", "Financeiro", "Acesso", "Financeiro"],
    "Exceções_identificadas": [3, 2, 4, 3, 1],
    "Cobertura_amostral_%": [95, 90, 85, 92, 88]
})

# ================================
# KPI GERAL (TOPO DA PÁGINA)
# ================================

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("Total de Processos Monitorados", "128", "+5 vs semana anterior")
    st.markdown("</div>", unsafe_allow_html=True)

with col2:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("Achados Identificados", f"{len(df_achados)}", "-3 vs semana anterior")
    st.markdown("</div>", unsafe_allow_html=True)

with col3:
    st.markdown("<div class='metric-card'>", unsafe_allow_html=True)
    st.metric("Alertas Críticos", f"{len(df_alertas_criticos)}", "+1 vs semana anterior")
    st.markdown("</div>", unsafe_allow_html=True)

st.write("---")

# ================================
# ABAS POR INDICADOR
# ================================
tab_overview, tab_achados, tab_alertas, tab_sla, tab_controles = st.tabs([
    "📊 Visão Geral",
    "📁 Achados Identificados",
    "🚨 Alertas Críticos",
    "⏱ SLA de Tratativa",
    "🛡 Controles Monitorados",
])

# =========
# 1) VISÃO GERAL
# =========
with tab_overview:
    st.markdown("<h2 class='subtitle'>Visão Geral dos Indicadores</h2>", unsafe_allow_html=True)

    col_g1, col_g2 = st.columns(2)

    # Tendência geral de achados
    with col_g1:
        fig_trend = px.line(
            df_trend,
            x="Semana",
            y="Achados",
            markers=True,
            title="Tendência de Achados (Semanal)",
        )
        fig_trend.update_traces(line_color=COLOR_PINK)
        st.plotly_chart(fig_trend, width="stretch")

    # Alertas críticos por semana
    with col_g2:
        fig_alert = px.bar(
            df_trend,
            x="Semana",
            y="Alertas_Criticos",
            title="Alertas Críticos por Semana",
        )
        st.plotly_chart(fig_alert, width="stretch")

    st.write("### Resumo consolidado")
    resumo = df_achados.groupby(["Processo", "Criticidade"]).size().reset_index(name="Qtd_Achados")
    st.dataframe(resumo, width="stretch")

# =========
# 2) ACHADOS IDENTIFICADOS
# =========
with tab_achados:
    st.markdown("<h2 class='subtitle'>Achados Identificados – Detalhamento</h2>", unsafe_allow_html=True)

    # Filtros
    col_f1, col_f2, col_f3 = st.columns(3)
    with col_f1:
        filtro_processo = st.selectbox(
            "Filtrar por processo",
            options=["Todos"] + sorted(df_achados["Processo"].unique().tolist()),
            index=0
        )
    with col_f2:
        filtro_criticidade = st.selectbox(
            "Filtrar por criticidade",
            options=["Todos"] + sorted(df_achados["Criticidade"].unique().tolist()),
            index=0
        )
    with col_f3:
        filtro_status = st.selectbox(
            "Filtrar por status",
            options=["Todos"] + sorted(df_achados["Status"].unique().tolist()),
            index=0
        )

    df_filtrado = df_achados.copy()
    if filtro_processo != "Todos":
        df_filtrado = df_filtrado[df_filtrado["Processo"] == filtro_processo]
    if filtro_criticidade != "Todos":
        df_filtrado = df_filtrado[df_filtrado["Criticidade"] == filtro_criticidade]
    if filtro_status != "Todos":
        df_filtrado = df_filtrado[df_filtrado["Status"] == filtro_status]

    col_a1, col_a2 = st.columns(2)

    with col_a1:
        fig_proc = px.bar(
            df_filtrado.groupby("Processo").size().reset_index(name="Qtd_Achados"),
            x="Processo",
            y="Qtd_Achados",
            title="Achados por Processo"
        )
        st.plotly_chart(fig_proc, width="stretch")

    with col_a2:
        fig_crit = px.pie(
            df_filtrado,
            names="Criticidade",
            title="Distribuição por Criticidade"
        )
        st.plotly_chart(fig_crit, width="stretch")

    st.write("### Tabela detalhada de achados")
    st.dataframe(df_filtrado, width="stretch")

# =========
# 3) ALERTAS CRÍTICOS
# =========
with tab_alertas:
    st.markdown("<h2 class='subtitle'>Alertas Críticos</h2>", unsafe_allow_html=True)

    col_c1, col_c2 = st.columns(2)

    with col_c1:
        fig_dias_aberto = px.bar(
            df_alertas_criticos,
            x="ID",
            y="Dias_em_aberto",
            color="Processo",
            title="Dias em Aberto por Alerta Crítico"
        )
        st.plotly_chart(fig_dias_aberto, width="stretch")

    with col_c2:
        fig_proc_crit = px.bar(
            df_alertas_criticos.groupby("Processo").size().reset_index(name="Qtd_Alertas_Criticos"),
            x="Processo",
            y="Qtd_Alertas_Criticos",
            title="Alertas Críticos por Processo"
        )
        st.plotly_chart(fig_proc_crit, width="stretch")

    st.write("### Tabela de alertas críticos")
    st.dataframe(df_alertas_criticos, width="stretch")

# =========
# 4) SLA DE TRATATIVA
# =========
with tab_sla:
    st.markdown("<h2 class='subtitle'>SLA de Tratativa de Achados</h2>", unsafe_allow_html=True)

    col_s1, col_s2 = st.columns(2)

    with col_s1:
        fig_box = px.box(
            df_sla,
            x="Criticidade",
            y="Dias_em_aberto",
            title="Distribuição de Dias em Aberto por Criticidade"
        )
        st.plotly_chart(fig_box, width="stretch")

    with col_s2:
        fig_status = px.bar(
            df_sla.groupby("Status")["Dias_em_aberto"].mean().reset_index(),
            x="Status",
            y="Dias_em_aberto",
            title="Média de Dias em Aberto por Status"
        )
        st.plotly_chart(fig_status, width="stretch")

    st.write("### Detalhamento por achado")
    st.dataframe(df_sla, width="stretch")

# =========
# 5) CONTROLES MONITORADOS
# =========
with tab_controles:
    st.markdown("<h2 class='subtitle'>Controles Monitorados</h2>", unsafe_allow_html=True)

    col_ct1, col_ct2 = st.columns(2)

    with col_ct1:
        fig_exc = px.bar(
            df_controles,
            x="Controle",
            y="Exceções_identificadas",
            title="Exceções Identificadas por Controle"
        )
        st.plotly_chart(fig_exc, width="stretch")

    with col_ct2:
        fig_cob = px.bar(
            df_controles,
            x="Controle",
            y="Cobertura_amostral_%",
            title="Cobertura Amostral por Controle (%)"
        )
        st.plotly_chart(fig_cob, width="stretch")

    st.write("### Detalhamento de controles")
    st.dataframe(df_controles, width="stretch")

# ================================
# RODAPÉ
# ================================
st.write("---")
st.markdown(
    f"<p style='text-align:center; color:{COLOR_BLACK};'>Dashboard de Auditoria Contínua • VTEX Inspired • Streamlit</p>",
    unsafe_allow_html=True
)
