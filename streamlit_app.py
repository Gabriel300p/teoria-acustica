"""
Demo web: simulação acústica interativa.

Na raiz do projeto:
  streamlit run streamlit_app.py
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
if str(ROOT) not in sys.path:
    sys.path.insert(0, str(ROOT))

import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from src import acoustics
from src.demo_interactive import transmission_table
from src.materials import materials_for_experiment, sample_thickness_m

FREQS_DEFAULT = [500.0, 1000.0, 3000.0]

st.set_page_config(page_title="Demo acústica", layout="wide")
st.title("Simulação visual — transmissão (massa fixa, material variável)")

mass_g = st.sidebar.slider("Massa (g)", 10.0, 200.0, 50.0, 1.0)
area_cm2 = st.sidebar.slider("Área frontal (cm²)", 10.0, 400.0, 100.0, 5.0)
freq_highlight = st.sidebar.slider("Frequência para barras (Hz)", 200.0, 8000.0, 1000.0, 50.0)

df = transmission_table(mass_g, area_cm2, FREQS_DEFAULT)
f_pick = min(FREQS_DEFAULT, key=lambda f: abs(f - freq_highlight))
sub = df[df["freq_hz"] == f_pick].sort_values("amplitude_pressao_norm")

c1, c2 = st.columns(2)
with c1:
    fig_bar = px.bar(
        sub,
        x="material_name",
        y="amplitude_pressao_norm",
        title=f"Amplitude @ {f_pick:.0f} Hz (mais próxima de {freq_highlight:.0f} Hz)",
        labels={"amplitude_pressao_norm": "Amplitude (norm.)", "material_name": "Material"},
    )
    fig_bar.update_xaxes(tickangle=55)
    st.plotly_chart(fig_bar, use_container_width=True)

with c2:
    pivot = df.pivot_table(index="material_name", columns="freq_hz", values="amplitude_pressao_norm", aggfunc="mean")
    fig_heat = px.imshow(
        pivot,
        labels=dict(x="Frequência (Hz)", y="Material", color="Amplitude"),
        title="Material × frequência",
        aspect="auto",
    )
    st.plotly_chart(fig_heat, use_container_width=True)

st.subheader("Perfil 1D ilustrativo (ar → chapa → ar)")
mat_options = {m.name: m for m in materials_for_experiment()}
name = st.selectbox("Material", list(mat_options.keys()))
f_b = st.slider("Frequência perfil (Hz)", 200.0, 6000.0, 1000.0, 50.0)
mat = mat_options[name]
mass_kg = mass_g * 1e-3
area_m2 = area_cm2 * 1e-4
L = sample_thickness_m(mass_kg, mat.rho_kg_m3, area_m2)
x, u = acoustics.layered_1d_snapshot(mat, L, f_b, n_points=400)
fig_prof = go.Figure(go.Scatter(x=x * 1000.0, y=u, mode="lines"))
fig_prof.update_layout(
    title=f"{name} — L = {L * 1000:.2f} mm",
    xaxis_title="x (mm)",
    yaxis_title="u (arb.)",
)
st.plotly_chart(fig_prof, use_container_width=True)

st.subheader("Onda 1D homogénea (ar) — só demonstração FD")
st.caption("Não confundir com o modelo de laje; ver docstring em `acoustics.wave_equation_1d_fd`.")
if "u_hist" not in st.session_state:
    x_fd, t_fd, u_hist = acoustics.wave_equation_1d_fd(
        length_m=1.0,
        v_m_s=343.0,
        n_points=300,
        total_time_s=0.02,
        source_freq_hz=1000.0,
        source_index=20,
    )
    st.session_state["x_fd"] = x_fd
    st.session_state["t_fd"] = t_fd
    st.session_state["u_hist"] = u_hist

n_steps = st.session_state["u_hist"].shape[0]
idx = st.slider("Instante (índice tempo)", 0, n_steps - 1, n_steps - 1, max(1, n_steps // 200))
fig_fd = go.Figure(
    go.Scatter(x=st.session_state["x_fd"], y=st.session_state["u_hist"][idx], mode="lines")
)
fig_fd.update_layout(
    title=f"t ≈ {st.session_state['t_fd'][idx]:.5f} s",
    xaxis_title="x (m)",
    yaxis_title="u (arb.)",
)
st.plotly_chart(fig_fd, use_container_width=True)
