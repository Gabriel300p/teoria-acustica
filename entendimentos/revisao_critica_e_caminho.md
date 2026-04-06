# Revisão crítica e caminho para publicação

Este documento registra os pontos levantados na avaliação mais exigente do trabalho (abril 2026) e como o projeto deve responder.

---

## 1. O que está sólido

- **Desenho experimental:** massa fixa (50 g), 13 materiais, três frequências, repetições com ruído. Isola a variável material/impedância.
- **Estatística:** ANOVA F~31, p~10^-38; Z×amplitude correlação significativa; 29 testes automatizados passando.
- **Resultado não trivial:** a **ordem dos materiais muda com a frequência** (boxplots 500/1000/3000 Hz). Se confirmado experimentalmente, é publicável.
- **Sensibilidade ±20%** em eta: conclusão qualitativa robusta nos três cenários.
- **Pipeline de validação:** `validation.py` + Spearman por frequência prontos para receber CSV real.

---

## 2. Pontos de atenção crítica

### 2.1 `arduino_exemplo.csv` é sintético

- Valores float de 16 casas decimais, distribuição regular.
- Rotulado como "exemplo" no código e no notebook, **mas** se apresentado sem contexto parece dado real.
- **Ação:** aviso visual inequívoco na secção 8 do notebook e no ficheiro CSV.

### 2.2 O modelo "é feito para dar certo" (circularidade)

- `acoustics.py` usa Z e eta — variáveis que **por definição** diferem entre materiais com a mesma massa.
- A sensibilidade ±20% **atenua** a objeção (resultado sobrevive a perturbações), mas **não a elimina**: as premissas contêm a resposta.
- **Resposta honesta:** assumir que a simulação é **prova de conceito** (coerência interna), não prova empírica. O elo decisivo é o Arduino.

### 2.3 "Hipótese de Gabriel" é um facto trivial

- A afirmação ∃ m₁,m₂ : m_g1 = m_g2 ∧ Z₁ ≠ Z₂ é conhecida de qualquer engenheiro de acústica.
- Não é uma contribuição nova em si. A notação formal não transforma facto conhecido em descoberta.
- **O que seria contribuição:** evidência empírica organizada (rankings por frequência) + demonstração quantitativa que a comunidade não formalizou **neste contexto** específico.

### 2.4 Ponte com Relatividade Geral é perigosa sem quantificação

- m_eff = m₀ + E_vib/c² é correto em princípio.
- **Ordem de grandeza:** para uma amostra de 50 g vibrando a 1 kHz com amplitude ~1 mm:
  - E_vib ~ ½ m ω² A² ~ ½ × 0.05 × (2π×1000)² × (0.001)² ~ 1 J (ordem otimista)
  - ΔE/c² ~ 1 / (9×10¹⁶) ~ 10⁻¹⁷ kg
  - Efeito real em vibração acústica típica: **10⁻²⁵ a 10⁻³⁰ kg** — completamente imensurável.
- Mencionar "retroalimentação assimétrica" sem esta magnitude pode parecer pseudociência.
- **Ação:** quantificar no notebook; mover para "discussão e trabalho futuro" com aviso de magnitude.

---

## 3. O que é genuinamente interessante

**A inversão de ranking com a frequência** — visível nos boxplots:
- Madeira pode superar PVC em 500 Hz mas perder em 3 kHz.
- Não é óbvio (depende da combinação espessura/atenuação/frequência no modelo).
- **Se confirmado experimentalmente**, é resultado publicável em acústica aplicada.

---

## 4. Separação em duas camadas

| Camada | Conteúdo | Sustentação | Destino |
|--------|----------|-------------|---------|
| **Empírica** | Massa fixa → transmissão varia → ranking muda com frequência | Simulação (prova de conceito) + Arduino (validação) | **Paper** |
| **Especulativa** | Ponte T_μν, E_vib/c², "assimetria vibracional-gravitacional" | Princípio correto; magnitude imensurável neste experimento | **Discussão / trabalho futuro** (com quantificação) |

---

## 5. Próximos passos concretos (por prioridade)

1. **Montar Arduino** (protocolo em `docs/Experimentos/`): buzzer + KY-038 + caixa vedada + amostras pesadas em balança.
2. **Coletar CSV real** com colunas `material_key`, `freq_hz`, `media_adc`.
3. **Rodar `validation.py`** com Spearman — comparar rankings simulados vs medidos por frequência.
4. **Se rankings concordarem:** resultado publicável (acústica aplicada).
5. **Se não concordarem:** calibrar eta por material — e isso **também** é resultado (o modelo precisa de ajuste, mas a variação entre materiais persiste).
