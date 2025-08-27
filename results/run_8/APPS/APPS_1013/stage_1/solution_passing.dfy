method solve(s: string) returns (result: string)
{
    var lines := Split(s, '\n');
    if |lines| < 2 {
        result := "0\n";
        return;
    }
    
    var dimensions := Split(lines[0], ' ');
    if |dimensions| < 2 {
        result := "0\n";
        return;
    }
    
    var rows := StringToInt(dimensions[0]);
    var cols := StringToInt(dimensions[1]);
    
    // Find the position of '1' in the grid
    var found := false;
    var row := 0;
    var col := 0;
    
    var lineIdx := 1;
    while lineIdx < |lines| && lineIdx <= rows
    {
        if |lines[lineIdx]| > 0 {
            var rowData := Split(lines[lineIdx], ' ');
            var colIdx := 0;
            while colIdx < |rowData|
            {
                if |rowData[colIdx]| > 0 && rowData[colIdx][0] == '1' {
                    found := true;
                    row := lineIdx - 1;
                    col := colIdx;
                    break;
                }
                colIdx := colIdx + 1;
            }
            if found { break; }
        }
        lineIdx := lineIdx + 1;
    }
    
    if !found {
        result := "0\n";
        return;
    }
    
    // Check if the '1' is on the border
    if row == 0 || row == rows - 1 || col == 0 || col == cols - 1 {
        result := "2\n";
    } else {
        result := "4\n";
    }
}

method Split(s: string, delimiter: char) returns (parts: seq<string>)
{
    parts := [];
    var current := "";
    var i := 0;
    
    while i < |s|
    {
        if s[i] == delimiter {
            parts := parts + [current];
            current := "";
        } else {
            current := current + [s[i]];
        }
        i := i + 1;
    }
    
    if |current| > 0 {
        parts := parts + [current];
    }
}

method StringToInt(s: string) returns (n: int)
{
    n := 0;
    var i := 0;
    while i < |s|
    {
        if '0' <= s[i] <= '9' {
            n := n * 10 + (s[i] as int - '0' as int);
        }
        i := i + 1;
    }
}