// Consulta os valores da API do SIDRA e promove a primeira linha a cabeçalho.
(url as text) as table =>
let
    Resposta = Json.Document(Web.Contents(url, [Timeout = #duration(0, 0, 1, 0)])),
    Cabecalho = Resposta{0},
    NomesColunas = List.Transform(Record.FieldValues(Cabecalho), each Text.From(_)),
    Linhas = List.Transform(List.Skip(Resposta, 1), each Record.FieldValues(_)),
    Tabela = Table.FromRows(Linhas, NomesColunas)
in
    Tabela
