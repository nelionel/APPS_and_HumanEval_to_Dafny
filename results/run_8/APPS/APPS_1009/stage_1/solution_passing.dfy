method solve(input: string) returns (result: string)
{
    var lines := SplitLines(input);
    var firstLine := SplitSpaces(lines[0]);
    var n := StringToInt(firstLine[0]);
    var k := StringToInt(firstLine[1]);
    
    var secondLine := SplitSpaces(lines[1]);
    var L := new int[n];
    var j := 0;
    while j < n
        invariant 0 <= j <= n
    {
        L[j] := StringToInt(secondLine[j]);
        j := j + 1;
    }
    
    var i := 0;
    var p := 0;
    var z := 1;
    var R := new int[k];
    var idx := 0;
    while idx < k
        invariant 0 <= idx <= k
    {
        R[idx] := 0;
        idx := idx + 1;
    }
    
    while i < n
        invariant 0 <= i <= n
        invariant 0 <= p < k
    {
        R[p] := R[p] + L[n-1-i];
        p := p + z;
        i := i + 1;
        if p == k || p == -1 {
            z := z * (-1);
            if p == k {
                p := p - 1;
            } else {
                p := p + 1;
            }
        }
    }
    
    var maxVal := R[0];
    var m := 1;
    while m < k
        invariant 1 <= m <= k
    {
        if R[m] > maxVal {
            maxVal := R[m];
        }
        m := m + 1;
    }
    
    result := IntToString(maxVal);
}

function SplitLines(s: string): seq<string>
{
    if |s| == 0 then []
    else
        var newlinePos := FindChar(s, '\n');
        if newlinePos == -1 then [s]
        else [s[0..newlinePos]] + SplitLines(s[newlinePos+1..])
}

function SplitSpaces(s: string): seq<string>
{
    if |s| == 0 then []
    else
        var spacePos := FindChar(s, ' ');
        if spacePos == -1 then [s]
        else [s[0..spacePos]] + SplitSpaces(s[spacePos+1..])
}

function FindChar(s: string, c: char): int
{
    FindCharHelper(s, c, 0)
}

function FindCharHelper(s: string, c: char, index: int): int
{
    if index >= |s| then -1
    else if s[index] == c then index
    else FindCharHelper(s, c, index + 1)
}

function StringToInt(s: string): int
{
    StringToIntHelper(s, 0, 0)
}

function StringToIntHelper(s: string, index: int, acc: int): int
{
    if index >= |s| then acc
    else
        var digit := s[index] as int - '0' as int;
        StringToIntHelper(s, index + 1, acc * 10 + digit)
}

function IntToString(n: int): string
{
    if n == 0 then "0"
    else IntToStringHelper(n, "")
}

function IntToStringHelper(n: int, acc: string): string
{
    if n == 0 then acc
    else
        var digit := (n % 10) as char + ('0' as char - 0 as char);
        IntToStringHelper(n / 10, [digit] + acc)
}