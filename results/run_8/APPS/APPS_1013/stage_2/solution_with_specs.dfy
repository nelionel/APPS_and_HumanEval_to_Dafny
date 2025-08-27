function Split(s: string, delimiter: char): seq<string>

function StringToInt(s: string): int

method solve(s: string) returns (result: string)
    requires |s| > 0
    ensures result == "2\n" || result == "4\n"
    ensures |result| > 0
    ensures result[|result|-1] == '\n'
{
    var lines := Split(s, '\n');
    if |lines| < 2 {
        result := "4\n";
        return;
    }
    
    var dimensions := Split(lines[0], ' ');
    if |dimensions| < 2 {
        result := "4\n";
        return;
    }
    
    var rows := StringToInt(dimensions[0]);
    var cols := StringToInt(dimensions[1]);
    
    if rows < 3 || cols < 3 {
        result := "4\n";
        return;
    }
    
    // Check if any good cell ('1') is on the border
    var onBorder := false;
    
    var lineIdx := 1;
    while lineIdx <= rows && lineIdx < |lines| && !onBorder
        decreases rows - lineIdx + 1
    {
        if |lines[lineIdx]| > 0 {
            var rowData := Split(lines[lineIdx], ' ');
            var colIdx := 0;
            while colIdx < |rowData| && colIdx < cols && !onBorder
                decreases cols - colIdx
            {
                if |rowData[colIdx]| > 0 && rowData[colIdx][0] == '1' {
                    var row := lineIdx - 1;
                    var col := colIdx;
                    // Check if on border (excluding corners)
                    if (row == 0 || row == rows - 1 || col == 0 || col == cols - 1) &&
                       !(row == 0 && col == 0) && !(row == 0 && col == cols - 1) &&
                       !(row == rows - 1 && col == 0) && !(row == rows - 1 && col == cols - 1) {
                        onBorder := true;
                    }
                }
                colIdx := colIdx + 1;
            }
        }
        lineIdx := lineIdx + 1;
    }
    
    if onBorder {
        result := "2\n";
    } else {
        result := "4\n";
    }
}