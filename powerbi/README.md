# Versão em Power BI

Esta pasta é o ponto de partida do relatório em Power BI, feito sobre as mesmas tabelas que alimentam o painel web. O objetivo é o mesmo painel, agora com um modelo em esquema estrela e as regras escritas em DAX.

O relatório de resumo da temporada está em [`Dashboard-F1.pbix`](Dashboard-F1.pbix) (abre no Power BI Desktop). Os demais arquivos desta pasta são o material de base para construir e ampliar o relatório:

| Arquivo | Para que serve |
|---|---|
| [`F1_2026_para_PowerBI.xlsx`](F1_2026_para_PowerBI.xlsx) | **Caminho mais fácil.** As 8 tabelas do modelo em um só arquivo, com os nomes exatos que as medidas esperam. Gerado por [`gerar_excel_powerbi.py`](gerar_excel_powerbi.py) |
| [`consultas.pq`](consultas.pq) | Alternativa: consultas do Power Query (M) que leem os CSVs de `data/processed/` |
| [`medidas.dax`](medidas.dax) | 57 medidas DAX: pontos, classificação com desempate, título decidido, pit stops e auditoria |
| [`imagens/`](imagens/) | Emblemas das 11 equipes (sigla sobre a cor da equipe) e as taças de campeão, em PNG e SVG, iguais às do painel web. São desenhos próprios, não os logotipos oficiais |
| [`tema-f1.json`](tema-f1.json) | Tema com as mesmas cores e fontes do painel web (versão clara) |
| [`roteiro-paginas.md`](roteiro-paginas.md) | Páginas, visuais e campos de cada gráfico, espelhando as abas do painel web |

## Modelo de dados

Esquema estrela: três dimensões (calendário, pilotos, equipes) e cinco tabelas de fatos. Todas as relações são de **muitos para um**, com filtro em **uma direção** (da dimensão para o fato).

```mermaid
erDiagram
    CALENDARIO ||--o{ RESULTADOS_CORRIDA : "Rodada"
    CALENDARIO ||--o{ RESULTADOS_SPRINT  : "Rodada"
    CALENDARIO ||--o{ QUALIFICACAO       : "Rodada"
    CALENDARIO ||--o{ PIT_STOPS          : "Rodada"
    CALENDARIO ||--o{ VOLTAS_RAPIDAS     : "Rodada"
    PILOTOS    ||--o{ RESULTADOS_CORRIDA : "Piloto_ID"
    PILOTOS    ||--o{ RESULTADOS_SPRINT  : "Piloto_ID"
    PILOTOS    ||--o{ QUALIFICACAO       : "Piloto_ID"
    PILOTOS    ||--o{ PIT_STOPS          : "Piloto_ID"
    PILOTOS    ||--o{ VOLTAS_RAPIDAS     : "Piloto_ID"
    EQUIPES    ||--o{ RESULTADOS_CORRIDA : "Equipe_ID"
    EQUIPES    ||--o{ RESULTADOS_SPRINT  : "Equipe_ID"
    EQUIPES    ||--o{ QUALIFICACAO       : "Equipe_ID"
    EQUIPES    ||--o{ PIT_STOPS          : "Equipe_ID"
    EQUIPES    ||--o{ VOLTAS_RAPIDAS     : "Equipe_ID"
```

| Tipo | Tabela | Chave |
|---|---|---|
| Dimensão | `Calendário` | `Rodada` |
| Dimensão | `Pilotos` | `Piloto_ID` |
| Dimensão | `Equipes` | `Equipe_ID` |
| Fato | `Resultados_Corrida`, `Resultados_Sprint`, `Qualificação`, `Pit_Stops`, `Voltas_Rápidas` | `Rodada`, `Piloto_ID` e `Equipe_ID` |
| Medidas | `_Medidas` (tabela vazia só para guardar as medidas) | |

As tabelas de classificação (`Classif_*`) não entram no modelo. A classificação é calculada pelas medidas, como no painel web, para responder a qualquer intervalo de corridas.

## Como montar, passo a passo

1. **Dados.** Baixe o arquivo [`F1_2026_para_PowerBI.xlsx`](F1_2026_para_PowerBI.xlsx).
2. **Carregar.** No Power BI Desktop: *Obter dados > Excel*, escolha o arquivo, **marque as 8 tabelas** (Calendário, Pilotos, Equipes, Resultados_Corrida, Resultados_Sprint, Qualificação, Pit_Stops e Voltas_Rápidas) e clique em *Carregar*. É um passo só.
3. *(Alternativa, se preferir ler direto dos CSVs: use o [`consultas.pq`](consultas.pq). Cada bloco é uma consulta em branco.)*
4. **Relações.** Na *Exibição de modelo*, o Power BI pode criar algumas relações sozinho. Confira e complete as 15 do diagrama acima (muitos para um, filtro em uma direção). Se aparecer alguma relação extra ou de muitos para muitos, exclua.
5. **Tabela de medidas.** *Modelagem > Nova tabela* com `_Medidas = { 1 }`, e oculte a coluna criada.
6. **Medidas.** Importe [`medidas.dax`](medidas.dax). No Tabular Editor 3, use *Arquivo > Novo > DAX Script*, cole e execute. No Power BI Desktop ou no Tabular Editor 2, crie cada medida e cole só a expressão, depois do sinal `=`.
7. **Formatos.** Ajuste na hora: pontos e contagens em número inteiro, `Pit Mediano (s)` com 1 casa decimal, `Taxa de Abandono` em porcentagem, `Largada Média` e `Chegada Média` com 1 casa.
8. **Tema.** *Exibição > Temas > Procurar temas* e escolha [`tema-f1.json`](tema-f1.json).
9. **Páginas.** Siga o [`roteiro-paginas.md`](roteiro-paginas.md).
10. **Imagens.** Para os emblemas e as taças, use *Inserir > Imagem* ou, para um emblema por equipe nas tabelas, uma coluna de URL de imagem. A forma mais simples é inserir a taça ao lado dos cartões de campeão e as imagens das equipes na página Equipes.

## Decisões que valem explicar

- **A classificação é calculada, não lida.** Em vez de importar a classificação pronta, a medida `Pontos` soma corridas e sprints. Assim o painel responde a qualquer filtro de rodadas.
- **Desempate pela contagem de melhores resultados.** A medida `Chave de Desempate` junta pontos, vitórias, segundos lugares e assim por diante num único número (2 dígitos por posição, até o 6º lugar), e o `RANKX` ordena por ele. Com 23 corridas, um empate além do 6º lugar é praticamente impossível.
- **`IN { 1, 2, 3 }` nos pódios, e não `<= 3`.** Em DAX, `BLANK() <= 3` é verdadeiro. Quem não terminou tem a posição vazia e entraria nos pódios por engano.
- **Título decidido ignora o filtro de rodadas.** As medidas desse bloco usam `ALL('Calendário')`, porque o campeão não depende do intervalo que o visitante escolheu.
- **Pit stops de 600 s ou mais ficam fora.** São as 21 paradas da bandeira vermelha de Monza (R13), de cerca de 31 minutos. Os dados originais permanecem na tabela.

## Conferência dos números

Com o filtro de rodadas **limpo** (temporada inteira, 23 corridas), o relatório deve mostrar exatamente estes valores. Eles foram calculados com as mesmas regras em pandas, a partir das mesmas tabelas, e batem com o painel web.

| Medida | Contexto | Valor esperado |
|---|---|---|
| `Pontos` | Kimi Antonelli | 442 |
| `Pontos` | Max Verstappen | 341 |
| `Pontos` | George Russell / Lewis Hamilton / Lando Norris | 294 / 284 / 283 |
| `Pontos` | Mercedes | 736 |
| `Pontos` | Ferrari / Red Bull | 545 / 485 |
| `Vitórias` | Antonelli / Mercedes | 10 / 13 |
| `Poles` | Antonelli / Russell | 8 / 6 |
| `Posição Piloto` | Antonelli, Verstappen, Russell, Norris, Hamilton | 1, 2, 3, 4, 5 |
| `Posição Equipe` | Mercedes, Ferrari, Red Bull | 1, 2, 3 |
| `Rodada do Título Pilotos` | (sem filtro) | 19 |
| `Rodada do Título Equipes` | (sem filtro) | 20 |
| `Poles Convertidas em Vitória` | (sem filtro) | 14 de 23 corridas |
| `Vencedores Diferentes` / `Equipes Vencedoras` | (sem filtro) | 6 / 4 |
| `Pit Stops` / `Pit Stops Excluídos` | (sem filtro) | 780 / 21 |
| `Pit Mediano (s)` | geral / Mercedes / Cadillac | 24,2 / 23,6 / 26,0 |
| `Pit Mais Rápido (s)` | geral | 17,1 (Nico Hülkenberg, R12) |
| `Largada Média`, `Chegada Média`, `Saldo Médio de Posições` | Antonelli | 3,83 / 3,30 / +0,52 |
| `Diferença p/ Pontos Oficiais Pilotos` e `Equipes` | qualquer piloto ou equipe | 0 |

**Teste do filtro de rodadas:** selecione as rodadas 19 a 23. Verstappen deve aparecer com 105 pontos e Antonelli com 77, como em "Últimas 5" do painel web.

> Estes são os valores finais da temporada (23 corridas, F1DB v2026.23.0). Se um dia os dados mudarem, rode `python run_pipeline.py`, depois `python powerbi/gerar_excel_powerbi.py`, e clique em *Atualizar* no Power BI apontando para o arquivo novo. O painel web e este relatório devem mostrar os mesmos números.

## Avisos honestos

- As medidas foram escritas e a lógica foi conferida em pandas, mas ainda **não foram executadas no Power BI Desktop**. A tabela de conferência acima existe para isso: se algum valor divergir, o problema está na medida (ou numa relação) e é fácil de localizar.
- O tema é o claro. A versão escura do painel web não foi portada.
