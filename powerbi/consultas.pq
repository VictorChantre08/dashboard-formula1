// =====================================================================================
//  Consultas do Power Query (linguagem M) · Painel F1 2026
//
//  Como usar (Power BI Desktop):
//   1. Página Inicial > Transformar dados > Gerenciar parâmetros > Novo parâmetro
//        Nome: PastaDados | Tipo: Texto | Valor atual: caminho da pasta data\processed no seu computador
//        Exemplo: C:\Projetos\dashboard-formula1\data\processed
//   2. Nova Fonte > Consulta em Branco > Editor Avançado, e cole cada bloco abaixo,
//      um por consulta, com o nome indicado no comentário "// Consulta:".
//   3. Comece pela função fnCsv, porque as demais dependem dela.
//
//  Por que uma função? Para ler 8 arquivos com a mesma regra (UTF-8, vírgula, cultura en-US
//  para os decimais com ponto) escrevendo essa regra uma única vez.
// =====================================================================================


// Consulta: fnCsv
(nome as text, tipos as list) as table =>
let
    Bruto  = Csv.Document(
                File.Contents(PastaDados & "\" & nome & ".csv"),
                [Delimiter = ",", Encoding = 65001, QuoteStyle = QuoteStyle.Csv]),
    Cabec  = Table.PromoteHeaders(Bruto, [PromoteAllScalars = true]),
    Tipado = Table.TransformColumnTypes(Cabec, tipos, "en-US")
in
    Tipado


// ---------------------------- DIMENSÕES ----------------------------

// Consulta: Calendário
let
    Fonte = fnCsv("Calendário", {
        {"Rodada", Int64.Type}, {"Data", type date}, {"Voltas", Int64.Type},
        {"Distância_km", type number}, {"Extensão_km", type number}, {"Curvas", Int64.Type}})
in
    Fonte


// Consulta: Pilotos
let
    Fonte = fnCsv("Pilotos", {
        {"Número", Int64.Type}, {"Data_Nascimento", type date}, {"Posição_Campeonato", Int64.Type},
        {"Pontos_Oficiais", type number}, {"Pontos_Corridas", type number}, {"Pontos_Sprints", type number},
        {"Pontos_Calculados", type number}, {"Diferença", type number}, {"GPs_Disputados", Int64.Type},
        {"Vitórias", Int64.Type}, {"Pódios", Int64.Type}, {"Poles", Int64.Type},
        {"Voltas_Mais_Rápidas", Int64.Type}, {"Abandonos", Int64.Type}})
in
    Fonte


// Consulta: Equipes
let
    Fonte = fnCsv("Equipes", {
        {"Posição_Campeonato", Int64.Type}, {"Pontos_Oficiais", type number}, {"Pontos_Corridas", type number},
        {"Pontos_Sprints", type number}, {"Pontos_Calculados", type number}, {"Diferença", type number},
        {"Vitórias", Int64.Type}, {"Pódios", Int64.Type}, {"Poles", Int64.Type}, {"Abandonos", Int64.Type}})
in
    Fonte


// ------------------------------ FATOS ------------------------------

// Consulta: Resultados_Corrida
let
    Fonte = fnCsv("Resultados_Corrida", {
        {"Rodada", Int64.Type}, {"Data", type date}, {"Número", Int64.Type},
        {"Grid", Int64.Type}, {"Posição", Int64.Type}, {"Voltas", Int64.Type}, {"Pontos", type number}})
in
    Fonte


// Consulta: Resultados_Sprint
let
    Fonte = fnCsv("Resultados_Sprint", {
        {"Rodada", Int64.Type}, {"Data", type date}, {"Número", Int64.Type},
        {"Grid", Int64.Type}, {"Posição", Int64.Type}, {"Voltas", Int64.Type}, {"Pontos", type number}})
in
    Fonte


// Consulta: Qualificação
let
    Fonte = fnCsv("Qualificação", {
        {"Rodada", Int64.Type}, {"Data", type date}, {"Número", Int64.Type}, {"Posição", Int64.Type},
        {"Q1_s", type number}, {"Q2_s", type number}, {"Q3_s", type number}})
in
    Fonte


// Consulta: Pit_Stops
// O arquivo traz TODAS as paradas, inclusive as 21 da bandeira vermelha de Monza (cerca de 31 minutos).
// A exclusão acontece nas medidas DAX (limite de 600 s), como no painel web. Os dados originais ficam intactos.
let
    Fonte = fnCsv("Pit_Stops", {
        {"Rodada", Int64.Type}, {"Data", type date}, {"Número", Int64.Type}, {"Ranking_Parada", Int64.Type},
        {"Parada", Int64.Type}, {"Volta", Int64.Type}, {"Tempo_s", type number}})
in
    Fonte


// Consulta: Voltas_Rápidas
let
    Fonte = fnCsv("Voltas_Rápidas", {
        {"Rodada", Int64.Type}, {"Data", type date}, {"Número", Int64.Type}, {"Ranking", Int64.Type},
        {"Volta", Int64.Type}, {"Tempo_s", type number}})
in
    Fonte
