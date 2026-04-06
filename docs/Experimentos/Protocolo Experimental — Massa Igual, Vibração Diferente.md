## Ideia central

Testar de forma prática se **objetos com a mesma massa** podem transmitir **som/vibração de maneiras muito diferentes**.

Se isso acontecer de forma clara e repetível, a conclusão é:

> a transmissão vibracional/acústica **não depende apenas da massa gravitacional**.

---

## O que este experimento realmente testa

Este experimento testa a hipótese operacional:

```text
“Materiais com a mesma massa podem apresentar transmissões acústicas muito diferentes.”
```

Isso é compatível com a formulação já descrita no material reunido: controlar a massa e comparar a resposta acústica entre amostras diferentes.

### O que ele pode mostrar com força

- massa igual **não gera** necessariamente vibração igual
    
- transmissão acústica depende de outras propriedades do material
    
- o comportamento vibracional não é explicado apenas pela massa
    

### O que ele não prova sozinho

- não prova uma nova teoria gravitacional
    
- não mede “gravidade” diretamente
    
- não valida, por si só, uma extensão da relatividade
    

Ele mede **transmissão de sinal vibracional/acústico**, não campo gravitacional.

---

## Hipótese

```text
Se materiais diferentes, todos com a mesma massa, deixarem passar quantidades diferentes de vibração/som, então a transmissão acústica não é determinada apenas pela massa gravitacional.
```

---

## Estrutura da lógica experimental

A lógica é simples:

1. manter a **massa** constante
    
2. variar o **material**
    
3. medir quanto som/vibração atravessa
    
4. comparar os resultados
    

Se a massa for a mesma e o resultado variar muito, então a massa sozinha não explica o fenômeno.

---

## Melhor versão do experimento

A melhor opção custo-benefício, sem depender de laboratório avançado, é:

```text
Arduino + buzzer piezo + sensor de som + caixa vedada + amostras com mesma massa + análise no computador
```

Essa é justamente a estrutura mais rigorosa entre as opções que você consolidou, porque reduz variações de volume, posição e ruído externo.

---

## Materiais necessários

### Eletrônica

- 1 Arduino Nano ou Uno
    
- 1 buzzer piezoelétrico 5V
    
- 1 sensor de som simples
    
- jumpers
    
- cabo USB
    
- computador com Python
    

### Estrutura física

- caixa de papelão firme ou MDF pequeno
    
- fita isolante
    
- fita dupla-face
    
- estilete ou tesoura
    
- régua
    
- balança de cozinha ou balança de precisão
    

### Amostras

Escolher entre 4 e 6 materiais diferentes, por exemplo:

- isopor
    
- borracha
    
- madeira
    
- alumínio
    
- plástico rígido
    
- papel compactado
    

O texto-base já propõe trabalhar com materiais variados e massa controlada.

---

## Custo estimado

Com base no que foi consolidado:

- Arduino: **R$ 40–60**
    
- sensor de som: **R$ 8–12**
    
- buzzer: **R$ 5**
    
- jumpers: **R$ 10**
    
- montagem física: baixo custo
    

### Total aproximado

```text
R$ 70–90
```

Esse valor já aparece na proposta anterior como custo-benefício realista.

---

## Montagem física

A estrutura ideal é:

```text
[BUZZER FIXO] -> [SLOT DA AMOSTRA] -> [SENSOR FIXO]
```

### Organização

- o buzzer fica fixo de um lado
    
- a amostra entra em um slot no meio
    
- o sensor fica fixo do outro lado
    
- a caixa deve ficar vedada para reduzir ruído externo
    

### Distância recomendada

```text
aproximadamente 10 cm entre emissor e receptor
```

Essa distância aparece como referência prática no protocolo original.

---

## Preparação das amostras

## Regra principal

Todas as amostras devem ter a **mesma massa**.

Exemplo:

```text
50 g para cada material
```

Essa condição é a base do experimento no material reunido.

## Regra ideal

Além da massa, tente manter:

- área frontal parecida
    
- encaixe semelhante
    
- cobertura total da passagem do som
    
- espessura próxima, quando possível
    

### Por quê?

Porque, se uma amostra veda totalmente e outra deixa frestas, você não estará comparando apenas materiais — estará comparando também vazamento lateral de som.

---

## Variáveis do experimento

## Variável controlada

```text
massa das amostras
```

## Variável alterada

```text
tipo de material
```

## Variável medida

```text
amplitude do sinal acústico/vibracional que chega ao sensor
```

---

## Passo a passo

## Etapa 1 — Montagem

1. fixe o buzzer de um lado da caixa
    
2. fixe o sensor do outro lado
    
3. crie um slot central para encaixar as amostras
    
4. vede a caixa com fita para reduzir interferência externa
    

## Etapa 2 — Referência sem material

Antes de testar qualquer amostra:

1. deixe o slot vazio
    
2. acione o buzzer
    
3. registre o valor do sensor
    

Esse valor será sua **referência-base**. Isso já estava previsto no material como etapa de calibração e comparação.

## Etapa 3 — Teste de cada amostra

Para cada material:

1. pese a amostra
    
2. confirme que está com a massa definida
    
3. encaixe no slot
    
4. emita o tom
    
5. registre o valor do sensor
    
6. retire a amostra
    
7. repita
    

## Etapa 4 — Repetição

Não faça só uma leitura.

### Mínimo aceitável

```text
5 repetições por material
```

### Ideal

```text
10 repetições por material
```

A repetição aumenta muito a confiabilidade e evita que um valor isolado distorça o resultado. A ideia de múltiplas leituras e média já aparece no protocolo consolidado.

---

## Frequências recomendadas

Para deixar o experimento mais forte, não use apenas uma frequência.

### Sugestão

- 500 Hz
    
- 1000 Hz
    
- 3000 Hz
    

### Por que isso importa?

Porque um material pode bloquear melhor uma faixa e transmitir melhor outra. Testar várias frequências torna o resultado mais sólido.

---

## O que medir

A medida prática será:

```text
quanto sinal chega ao sensor após atravessar a amostra
```

Você pode registrar:

- média do ADC
    
- amplitude pico a pico
    
- média das repetições
    
- desvio entre medições
    

No material anterior, a amplitude recebida já foi usada como proxy quantitativo da transmissão acústica.

---

## Tabela de coleta

```markdown
| Material             | Massa (g) | Frequência (Hz) | Rep 1 | Rep 2 | Rep 3 | Rep 4 | Rep 5 | Média | Desvio |
|---------------------|----------:|----------------:|------:|------:|------:|------:|------:|------:|-------:|
| Referência (vazio)  | 0         | 1000            |       |       |       |       |       |       |        |
| Isopor              | 50        | 1000            |       |       |       |       |       |       |        |
| Borracha            | 50        | 1000            |       |       |       |       |       |       |        |
| Madeira             | 50        | 1000            |       |       |       |       |       |       |        |
| Alumínio            | 50        | 1000            |       |       |       |       |       |       |        |
| Papel compactado    | 50        | 1000            |       |       |       |       |       |       |        |
```

---

## Critério de validação

A hipótese fica fortalecida se:

- todas as amostras tiverem massa igual
    
- e, mesmo assim, apresentarem respostas acústicas significativamente diferentes
    

### Exemplo de leitura correta

```text
“Mesmo com 50 g em todas as amostras, a transmissão medida variou muito entre os materiais.”
```

Isso sustenta a ideia de que a transmissão vibracional não depende só da massa.

---

## O que pode dar falso resultado

## 1. Frestas laterais

Se o som escapar pelos lados, o sensor pode medir vazamento, não travessia pelo material.

## 2. Amostras muito diferentes em forma

Uma chapa muito fina contra um bloco grosso não é comparação justa.

## 3. Sensor instável

Sensores baratos podem oscilar bastante.

## 4. Poucas repetições

Um valor isolado não basta.

## 5. Frequência única

Pode esconder comportamentos diferentes dos materiais.

---

## Como aumentar a confiabilidade

### Regras práticas

- use sempre a mesma posição
    
- vede bem o sistema
    
- faça várias repetições
    
- teste várias frequências
    
- fotografe as amostras
    
- anote tudo
    
- salve os dados em tabela
    

### Melhorias extras

- testar vibração por contato direto
    
- usar acelerômetro em vez de só microfone
    
- comparar transmissão no ar e transmissão mecânica
    

---

## Interpretação correta do resultado

## Se o resultado variar muito entre materiais

Conclusão:

```text
materiais com mesma massa podem transmitir vibração de formas muito diferentes
```

## Se o resultado variar pouco

Conclusão:

```text
neste arranjo específico, a diferença entre os materiais não apareceu com força suficiente
```

Isso não destrói necessariamente a ideia; pode indicar:

- montagem ruim
    
- sensor fraco
    
- pouca vedação
    
- frequência inadequada
    
- pouca sensibilidade experimental
    

---

## Formulação científica final

Se os dados saírem como esperado, você pode escrever:

> “Mantendo a massa constante entre amostras compostas por materiais diferentes, observou-se variação significativa na transmissão acústica medida no receptor. Isso indica que a capacidade de transmitir vibração não é determinada apenas pela massa gravitacional, mas depende das propriedades físicas internas de cada material.”

---

## Síntese

## Em uma frase

```text
O experimento não mede gravidade diretamente; ele mostra que massa igual não implica comportamento vibracional igual.
```

## Em termos práticos

Se dois objetos pesam igual, mas transmitem vibração de forma muito diferente, então a massa sozinha não explica a transmissão acústica.

---

## Próximos passos ideais

1. montar a versão com Arduino
    
2. definir 5 materiais
    
3. padronizar 50 g por amostra
    
4. fazer 5 a 10 repetições por material
    
5. testar 3 frequências
    
6. gerar tabela e gráfico
    
7. escrever conclusão com linguagem precisa
    

---

## Princípios práticos extraídos

- controlar uma variável é o coração de um bom experimento
    
- medir é melhor do que supor
    
- mesma massa não significa mesma resposta física
    
- resultado forte depende mais de método do que de intuição
    
- clareza conceitual é tão importante quanto o aparelho usado
    

---

## Perguntas para expandir depois

- como diferenciar transmissão no ar de transmissão por contato?
    
- qual o papel da densidade, elasticidade e porosidade?
    
- como medir vibração com acelerômetro em vez de microfone?
    
- como transformar esse experimento em algo mais próximo de um protocolo universitário?
    
- como modelar matematicamente o fenômeno?
    

---

## Tags

```markdown
#física #acústica #vibração #experimento #metodologia #hipótese #arduino #obsidian #massa #transmissão
```

---

## Fontes e aproximações

- O protocolo consolidado parte diretamente do material reunido no arquivo enviado, que descreve:
    
    - o controle da massa das amostras
        
    - a medição da transmissão acústica
        
    - o uso de Arduino, buzzer, sensor e análise quantitativa
        
- A conclusão central também está alinhada com a formulação já presente no texto: materiais de mesma massa podem apresentar transmissões acústicas diferentes, o que enfraquece a ideia de dependência direta apenas da massa.
    

Posso, no próximo passo, transformar isso em uma versão ainda mais formal, como um **documento de experimento científico completo**, com **objetivo, hipótese nula, hipótese alternativa, variáveis, método, análise e conclusão**.