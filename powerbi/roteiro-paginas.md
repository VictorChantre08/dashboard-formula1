# Roteiro das páginas

Cada página do relatório espelha uma aba do painel web. Os nomes entre colchetes são medidas de [`medidas.dax`](medidas.dax). Campos de tabela aparecem como `Tabela[Coluna]`.

**Segmentação em todas as páginas (exceto Corridas):** *Segmentação de dados* numérica, no estilo **Entre**, sobre `Calendário[Rodada]`. Ela faz o papel dos campos *De* e *Até* do painel web. Adicione também dois botões com indicadores (*Marcadores*) para "Temporada" (sem filtro) e "Últimas 5" (rodadas 19 a 23 hoje).

## 1 · Visão geral

| Visual | Campos | Observação |
|---|---|---|
| Cartão grande | `[Líder do Período]` e `[Pontos]` | O líder muda com a segmentação |
| Cartão | `[Texto do Título Pilotos]` | Fica fora da segmentação, pois usa `ALL('Calendário')` |
| Cartões | `[Corridas no Período]`, `[Próxima Corrida]`, `[Poles Convertidas em Vitória]`, `[Vencedores Diferentes]` | |
| Dois cartões de campeão | `[Rótulo da Taça Pilotos]` + `[Campeão de Pilotos]` + `[Texto do Título Pilotos]`; o mesmo para equipes | Use uma imagem de taça (própria ou genérica) ao lado. Não use o troféu oficial |
| Gráfico de linhas | Eixo `Calendário[Rodada]`, legenda `Pilotos[Sigla]`, valor `[Pontos Acumulados]` | Filtro do visual: Top 8 por `[Pontos na Temporada]`. Um botão alterna para `[Distância do Líder]` (parâmetro de campo) |
| Barras | `Equipes[Nome]` × `[Pontos]` | Classificação de construtores |
| Barras | `Equipes[Motor_Fabricante]` × `[Pontos]` | Fabricantes de motor |
| Barras | `Pilotos[Nome]` × `[Vitórias]` (filtro: maior que 0) | "Quem venceu" |

## 2 · Pilotos

| Visual | Campos |
|---|---|
| Tabela | `Pilotos[Nome]`, `[Posição Piloto]`, `[Pontos]`, `[Vitórias]`, `[Pódios]`, `[Poles]`, `[Voltas Mais Rápidas]`, `[Abandonos]`, `[Largada Média]`, `[Chegada Média]`, `[Saldo Médio de Posições]` |
| Gráfico de dispersão (detalhe do piloto) | Eixo X `Resultados_Corrida[Grid]`, eixo Y `Resultados_Corrida[Posição]`, detalhe `Calendário[GP]`. Ative a *drill-through* a partir do nome do piloto |

Ordene a tabela por `[Posição Piloto]` e use formatação condicional (barras de dados) em `[Pontos]`. O filtro `[Pontos]` não vazio deixa de fora os pilotos reserva.

## 3 · Equipes

| Visual | Campos |
|---|---|
| Tabela | `Equipes[Nome]`, `[Posição Equipe]`, `[Pontos]`, `[Vitórias]`, `[Pódios]`, `[Poles]`, `[Abandonos]`, `[Pit Mediano (s)]` |
| Matriz (mapa de calor) | Linhas `Equipes[Nome]`, colunas `Calendário[Rodada]`, valor `[Pontos]`, com formatação condicional em escala de cor |
| Barras empilhadas | `Equipes[Nome]` × `[Pontos]`, legenda `Pilotos[Nome]`: quem pontua dentro de cada equipe |
| Cartão | `[% dos Pontos da Equipe]` por piloto (use em tooltip) |

## 4 · Corridas

| Visual | Campos |
|---|---|
| Tabela de calendário | `Calendário[Rodada]`, `[Data]`, `[GP]`, `[Circuito]`, `[Vencedor]`, `[Pole]`, `[Volta_Mais_Rápida]`, `[Status]` |
| Tabela de detalhe (página de drill-through da rodada) | `Resultados_Corrida[Posição]`, `Pilotos[Nome]`, `Equipes[Nome]`, `[Grid]`, `[Posições Ganhas]`, `[Gap]`, `[Pontos]`, `[Motivo_Abandono]` |

Crie uma página oculta "Detalhe da corrida" com *drill-through* por `Calendário[Rodada]`. Essa página não usa a segmentação de rodadas.

A tabela mostra as 23 corridas da temporada, todas concluídas, com o campo `Status`. Em uma temporada em andamento, as corridas agendadas ficam sem vencedor, e o *drill-through* só deve ser usado nas concluídas.

## 5 · Pit stops

| Visual | Campos |
|---|---|
| Cartões | `[Pit Stops]`, `[Pit Mediano (s)]`, `[Pit Mais Rápido (s)]`, `[Pit Stops Excluídos]` |
| Gráfico de pontos (dispersão) | Eixo X `Pit_Stops[Tempo_s]` (filtro do visual: menor que 600), eixo Y `Equipes[Nome]`; linha de referência de `[Pit Mediano Geral (s)]` |
| Barras | `Equipes[Nome]` × `[Pit Mediano (s)]`, ordenadas do menor para o maior |
| Tabela | As 8 paradas mais rápidas: `Pilotos[Nome]`, `Calendário[GP]`, `Pit_Stops[Volta]`, `Pit_Stops[Tempo_s]` (Top N = 8, menor valor) |
| Nota de rodapé | "As 21 paradas da bandeira vermelha de Monza (R13) ficam de fora." Pode ser um cartão com `[Pit Stops Excluídos]` |

## Detalhes de acabamento (Power BI Desktop)

- Use o tema [`tema-f1.json`](tema-f1.json) e a fonte padrão do tema (Segoe UI).
- Defina a **ordem de leitura** e o **texto alternativo** de cada visual, como no painel web.
- Em cada gráfico, mantenha uma visão em tabela disponível (*Mostrar como tabela*), para quem não depende de cor.
- Dê o mesmo título às páginas do painel web: "Visão geral", "Pilotos", "Equipes", "Corridas", "Pit stops".
