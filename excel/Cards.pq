// ProjectRoot is a Text parameter set to the repository folder without a trailing slash.
let
    // Read only the records below the ARFF header.
    Source = Lines.FromBinary(File.Contents(ProjectRoot & "/data/raw/CreditCardFraudDetection.arff"), null, false, 65001),
    Header = List.FirstN(Source, each Text.Upper(Text.Trim(_)) <> "@DATA"),
    Names = List.Transform(List.Select(Header, each Text.StartsWith(Text.Upper(_), "@ATTRIBUTE ")), each Text.Split(_, " "){1}),
    Records = List.Select(List.Skip(Source, List.Count(Header) + 1), each Text.Trim(_) <> "" and not Text.StartsWith(_, "%")),
    // Preserve all 31 columns. Stop if the layout differs.
    Rows = Table.FromRows(List.Transform(Records, each Text.Split(_, ",")), Names),
    Types = List.Transform(Names, each {_, if _ = "Class" then type logical else if _ = "Time" then Int64.Type else type number}),
    Result = Table.TransformColumnTypes(Rows, Types, "en-US")
in
    Result
