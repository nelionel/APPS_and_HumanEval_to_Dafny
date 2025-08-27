method solve(input: string) returns (result: string)
    requires |input| > 0
    ensures result == "YES" || result == "NO"
    ensures result == "YES" ==> CanFormCrossesFromInput(input)
    ensures result == "NO" ==> !CanFormCrossesFromInput(input)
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
                if i + 2 <= n - 1 && j - 1 >= 0 && j + 1 <= n - 1 {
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
        if !success {
            break;
        }
    }
    
    if success {
        return "YES";
    } else {
        return "NO";
    }
}

predicate CanFormCrossesFromInput(input: string)
{
    var lines := SplitLines(input);
    if |lines| == 0 then true
    else
        var n := StringToInt(lines[0]);
        if n == 0 then true
        else
            var board := CreateBoard(lines, n);
            CanFormCrosses(board, n)
}

predicate CanFormCrosses(board: seq<seq<char>>, n