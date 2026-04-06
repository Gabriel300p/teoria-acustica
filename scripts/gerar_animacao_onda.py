#!/usr/bin/env python3
"""
Gera animação GIF da equação de onda 1D em ar (demonstração numérica).
Saída: resultados/onda_1d_animacao.gif
"""

from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.animation as animation
import numpy as np

from src.acoustics import wave_equation_1d_fd


def main() -> None:
    out = ROOT / "resultados"
    out.mkdir(parents=True, exist_ok=True)

    x, t, u_hist = wave_equation_1d_fd(
        length_m=1.0,
        v_m_s=343.0,
        n_points=300,
        total_time_s=0.02,
        source_freq_hz=1000.0,
        source_index=20,
    )

    n_steps = u_hist.shape[0]
    step = max(1, n_steps // 120)
    frames_idx = list(range(0, n_steps, step))

    y_max = float(np.max(np.abs(u_hist))) * 1.2
    if y_max < 1e-12:
        y_max = 1.0

    fig, ax = plt.subplots(figsize=(10, 3))
    (line,) = ax.plot(x, u_hist[0], color="steelblue", linewidth=1.2)
    ax.set_xlim(0, x[-1])
    ax.set_ylim(-y_max, y_max)
    ax.set_xlabel("x (m)")
    ax.set_ylabel("u (arb.)")
    title = ax.set_title("")

    def update(frame_i: int):
        i = frames_idx[frame_i]
        line.set_ydata(u_hist[i])
        title.set_text(f"Onda 1D em ar — t = {t[i]*1000:.2f} ms")
        return line, title

    ani = animation.FuncAnimation(
        fig, update, frames=len(frames_idx), interval=50, blit=True
    )
    gif_path = out / "onda_1d_animacao.gif"
    ani.save(str(gif_path), writer="pillow", fps=24, dpi=100)
    plt.close(fig)
    print(f"Animação gravada em: {gif_path}")


if __name__ == "__main__":
    main()
