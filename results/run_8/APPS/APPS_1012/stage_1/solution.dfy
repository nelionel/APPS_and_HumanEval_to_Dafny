method solve(input: string) returns (output: string)
{
    var lines := SplitLines(input);
    if |lines| == 0 { return ""; }
    
    var t := StringToInt(lines[0]);
    var result := "";
    
    var i := 1;
    while i <= t && i < |lines|
        invariant 1 <= i <= t + 1
        invariant i <= |lines|
    {
        var s := lines[i];
        var sorted_s := SortString(s);
        
        if |sorted_s| > 0 && sorted_s[0] == sorted_s[|sorted_s|-1] {
            result := result + "-1\n";
        } else {
            result := result + sorted_s + "\n";
        }
        i := i + 1;
    }
    
    return result;
}

method SplitLines(s: string) returns (lines: seq<string>)
{
    lines := [];
    var start := 0;
    var i := 0;
    while i < |s|
        invariant 0 <= i <= |s|
        invariant 0 <= start <= i
    {
        if s[i] == '\n' {
            lines := lines + [s[start..i]];
            start := i + 1;
        }
        i := i + 1;
    }
    if start < |s| {
        lines := lines + [s[start..]];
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

method SortString(s: string) returns (sorted: string)
{
    var chars := seq(|s|, i requires 0 <= i < |s| => s[i]);
    chars := SortChars(chars);
    sorted := chars;
}

method SortChars(chars: seq<char>) returns (sorted: seq<char>)
{
    sorted := chars;
    var n := |sorted|;
    var i := 0;
    while i < n
        invariant 0 <= i <= n
    {
        var j := i + 1;
        while j < n
            invariant i < j <= n
        {
            if sorted[j] < sorted[i] {
                var temp := sorted[i];
                sorted := sorted[i := sorted[j]][j := temp];
            }
            j := j + 1;
        }
        i := i + 1;
    }
}