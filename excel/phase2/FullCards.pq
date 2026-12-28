// ProjectRoot is a Text parameter set to the repository folder without a trailing slash.
let
    // Read the three interpretable fields from the full local export.
    Source = Csv.Document(
        File.Contents(ProjectRoot & "/data/clean/europe_cards.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.Csv]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Selected = Table.SelectColumns(Headers, {"elapsed_seconds", "amount", "is_fraud"}),
    Checked = Table.RenameColumns(Selected, {{"elapsed_seconds", "Time"}, {"amount", "Amount"}, {"is_fraud", "Class"}}),
    Typed = Table.TransformColumnTypes(Checked, {
        {"Time", Int64.Type}, {"Amount", Currency.Type}, {"Class", Int64.Type}
    }, "en-US"),
    // Time starts at the first transaction, so this is not an hour of the day.
    Flags = Table.TransformColumnTypes(Typed, {{"Class", type logical}}),
    WithHour = Table.AddColumn(Flags, "Elapsed hour",
        each Number.IntegerDivide([Time], 3600), Int64.Type)
in
    WithHour
