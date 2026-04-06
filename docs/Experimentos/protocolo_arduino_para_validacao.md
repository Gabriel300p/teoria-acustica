# Protocolo Arduino para validação (alinhado ao `validation.py`)

Este protocolo é uma versão **compacta e operacional** do protocolo em `Protocolo Experimental — Massa Igual, Vibração Diferente.md`, focada em gerar o **CSV** que o pipeline de validação (`src/validation.py`) espera.

---

## 1. Objetivo

Medir a transmissão acústica de **4 a 6 materiais** com **mesma massa** (50 g), em **pelo menos 2 frequências** (ex.: 1000 Hz, 3000 Hz), e comparar os **rankings** com a simulação via correlação de Spearman por frequência.

---

## 2. Hardware mínimo

| Item | Preço aprox. |
|------|-------------|
| Arduino Nano ou Uno | R$ 40–60 |
| Buzzer piezo 5V | R$ 5 |
| Sensor de som KY-038 ou similar (saída analógica) | R$ 8–12 |
| Jumpers + cabo USB | R$ 10 |
| Caixa vedada (papelão firme ou MDF) | material caseiro |
| Balança de cozinha (±1 g) | R$ 20–40 (opcional, se já tiver) |

**Total:** ~R$ 70–90.

---

## 3. Montagem

```
[BUZZER FIXO] --> [SLOT DA AMOSTRA] --> [SENSOR FIXO]
         |_______ ~10 cm _______|
                caixa vedada
```

- Buzzer e sensor **sempre na mesma posição** (fixar com fita/cola).
- Slot central: a amostra deve **cobrir toda a seção transversal** da passagem.
- Vedar a caixa com fita para reduzir ruído externo.

---

## 4. Preparação das amostras

- **Massa idêntica:** 50 g (mesma da simulação). Usar a balança.
- **Área frontal:** tentar manter próxima (cobrir o slot inteiro).
- **Materiais sugeridos** (alinhados a `materials.py`):
  - isopor (EPS)
  - borracha
  - madeira (pinho)
  - alumínio
  - plástico rígido (PVC)
  - papel compactado / cartão

Cada amostra recebe um **`material_key`** — mesma chave que em `src/materials.py` (ex.: `isopor`, `borracha`, `madeira`, `plastico`, `aluminio`, `papel`).

---

## 5. Procedimento de medição

Para **cada material** e **cada frequência**:

1. Inserir a amostra no slot. Vedar as bordas.
2. Gerar tom puro na frequência desejada (via `tone()` no Arduino ou via Python gerando sinal no buzzer).
3. Ler **N amostras** do ADC no sensor (ex.: N = 200 em ~200 ms).
4. Calcular **média** e opcionalmente **desvio** do ADC.
5. Registrar: `material_key`, `freq_hz`, `media_adc` (e opcionalmente `repeticao`).
6. **Repetir** pelo menos 3 vezes por condição (material × frequência), retirando e reposicionando a amostra entre repetições.

**Referência (sem material):** medir uma vez com slot vazio para cada frequência — serve como baseline.

---

## 6. Formato do CSV de saída

```csv
material_key,freq_hz,media_adc
isopor,1000,312
isopor,1000,308
isopor,1000,315
borracha,1000,456
borracha,1000,461
...
isopor,3000,287
...
```

- Cada linha = **uma medição** (ou a média de um bloco de N amostras do ADC).
- Se houver 3 repetições por condição, haverá 3 linhas por (material, freq.).
- O `validation.py` agrega por média automaticamente.
- **Guardar** o ficheiro em `data/arduino_medido.csv` (ou qualquer nome; atualizar o caminho no notebook).

---

## 7. Rodar a validação

```python
from src.validation import compare_simulation_to_arduino
from src.experiment import run_virtual_experiment

df_sim = run_virtual_experiment()
spearman_tbl, ranks_long = compare_simulation_to_arduino(df_sim, "data/arduino_medido.csv")
print(spearman_tbl)
```

Ou simplesmente substituir `data/arduino_exemplo.csv` pelo ficheiro real e executar a secção 8 do notebook.

---

## 8. O que verificar nos resultados

| Indicador | Significado |
|-----------|-------------|
| Spearman rho **positivo e significativo** (p < 0.05) | Rankings simulados e medidos concordam → modelo captura a física dominante |
| Spearman rho **baixo ou negativo** | Rankings divergem → modelo precisa de calibração (ajustar `eta_np_per_m`) |
| Rankings **mudam com a frequência** nos dados reais | Confirma o resultado mais interessante da simulação |

Ambos os resultados (concordância ou divergência) são publicáveis — o importante é colher dados reais e documentar a comparação.

---

## 9. Checklist antes de medir

- [ ] Buzzer e sensor fixos, caixa vedada
- [ ] Balança verificada; todas as amostras pesam 50 g (±1 g)
- [ ] `material_key` de cada amostra anotado (alinhado a `materials.py`)
- [ ] Script Arduino / Python de aquisição pronto
- [ ] Frequências definidas (pelo menos 1000 Hz e 3000 Hz)
- [ ] Medição de referência sem material (slot vazio)
- [ ] Pelo menos 3 repetições por condição
