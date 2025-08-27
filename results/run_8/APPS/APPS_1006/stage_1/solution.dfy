method solve(input: string) returns (result: string)
{
    var lines := SplitLines(input);
    if |lines| == 0 {
        return "YES";
    }
    
    var n := StringToInt(lines[0]);
    if n == 0 {
        return "YES";
    }
    
    var board := new char[n, n];
    
    // Read the board
    for i := 0 to n
        invariant 0 <= i <= n
    {
        if i + 1 < |lines| {
            var row := lines[i + 1];
            for j := 0 to n
                invariant 0 <= j <= n
            {
                if j < |row| {
                    board[i, j] := row[j];
                } else {
                    board[i, j] := '.';
                }
            }
        }
    }
    
    var success := true;
    
    // Try to place crosses
    for i := 0 to n
        invariant 0 <= i <= n
    {
        for j := 0 to n
            invariant 0 <= j <= n
        {
            if board[i, j] == '#' {
                // Check if we can form a cross with (i, j) as top
                if i + 2 < n && j - 1 >= 0 && j + 1 < n {
                    if board[i+1, j-1] == '#' && board[i+1, j] == '#' && 
                       board[i+1, j+1] == '#' && board[i+2, j] == '#' {
                        // Place the cross by marking cells as '.'
                        board[i, j] := '.';
                        board[i+1, j-1] := '.';
                        board[i+1, j] := '.';
                        board[i+1, j+1] := '.';
                        board[i+2, j] := '.';
                    } else {
                        success := false;
                        break;
                    }
                } else {
                    success := false;
                    break;
                }
            }
        }
        if !success { break; }
    }
    
    if success {
        result := "YES";
    } else {
        result := "NO";
    }
}

method SplitLines(input: string) returns (lines: seq<string>)
{
    lines := [];
    var current := "";
    var i := 0;
    
    while i < |input|
        invariant 0 <= i <= |input|
    {
        if input[i] == '\n' {
            lines := lines + [current];
            current := "";
        } else {
            current := current + [input[i]];
        }
        i := i + 1;
    }
    
    if |current| > 0 {
        lines := lines + [current];
    }
}

method StringToInt(s: string) returns (n: int)
{
    n := 0;
    var i := 0;
    
    while i < |s|
        invariant 0 <= i <= |s|
    {
        if '0' <= s[i] <= '9' {
            n := n * 10 + (s[i] as int - '0' as int);
        }
        i := i + 1;
    }
}