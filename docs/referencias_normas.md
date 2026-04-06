# Referências normativas e literatura (transmissão / atenuação)

## Normas ISO (enquadramento)

- **ISO 717 (partes 1 e 2):** avaliação do **isolamento ao som** em edifícios a partir de bandas de frequência — útil como **contexto** de como a engenharia civil quantifica desempenho acústico de elementos (pisos, paredes), em condições de laboratório e campo.

- **ISO 10140 (série):** métodos de ensaio em **laboratório** para medir o isolamento de elementos de construção (vibração / som de impacto e ar). Descreve montagens, câmaras e métricas padronizadas.

**Limite importante:** o modelo deste projeto (`src/acoustics.py`, `src/materials.py`) é **unidimensional**, **fenomenológico** (coeficientes `eta_np_per_m`) e **não** reproduz um ensaio ISO completo (geometria 3D, radiação lateral, junções, etc.). As normas servem para **ancorar linguagem e ordens de grandeza**, não para alegar conformidade normativa.

## Parâmetros `eta_np_per_m` em `materials.py`

Os valores de atenuação espacial (Neper/m, ordem de grandeza a ~1 kHz) são **ilustrativos**: combinam literatura dispersa de absorção/atenuação em materiais porosos, elastômeros e metais com **simplificações** fortes. Para **banca** ou publicação, o ideal é:

1. **Calibrar** contra medições próprias (Arduino + protocolo fixo), ou  
2. **Citar** tabelas de propriedades acústicas (handbooks de engenharia, fabricantes de materiais absorventes) e documentar a origem de cada ordem de grandeza.

## Leitura sugerida (geral)

- Cox & D'Antonio, *Acoustic Absorbers and Diffusers* (absorção e coeficientes).  
- Literatura de **impedância acústica** \(Z = \rho v_s\) e **coeficientes de interface** para incidência normal — alinhada ao tratamento usado em `acoustics.py`.
