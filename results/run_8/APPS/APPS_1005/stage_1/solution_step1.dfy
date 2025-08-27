method solve(input: string) returns (results: seq<int>)
{
    var lines := SplitByNewline(input);
    var t := StringToInt(lines[0]);
    var lineIndex := 1;
    var res: seq<int> := [];
    
    var i := 0;
    while i < t
        invariant 0 <= i <= t
        invariant |res| == i
        invariant lineIndex >= 1
    {
        var nkdLine := lines[lineIndex];
        var nkdParts := SplitBySpace(nkdLine);
        var n := StringToInt(nkdParts[0]);
        var k := StringToInt(nkdParts[1]);
        var d := StringToInt(nkdParts[2]);
        lineIndex := lineIndex + 1;
        
        var showsLine := lines[lineIndex];
        var showsParts := SplitBySpace(showsLine);
        var shows := ParseIntArray(showsParts);
        lineIndex := lineIndex + 1;
        
        var ans := d;
        var day := 0;
        while day <= n - d
            invariant 0 <= day <= n - d + 1
        {
            var segment := shows[day..day+d];
            var uniqueCount := CountUniqueShows(segment);
            if uniqueCount < ans {
                ans := uniqueCount;
            }
            day := day + 1;
        }
        res := res + [ans];
        i := i + 1;
    }
    
    results := res;
}

method CountUniqueShows(shows: seq<int>) returns (count: int)
{
    var seen: set<int> := {};
    var i := 0;
    while i < |shows|
        invariant 0 <= i <= |shows|
    {
        seen := seen + {shows[i]};
        i := i + 1;
    }
    count := |seen|;
}

method SplitByNewline(s: string) returns (lines: seq<string>)
{
    lines := [];
    var start := 0;
    var i := 0;
    while i <= |s|
        invariant 0 <= start <= i <= |s|
    {
        if i == |s| || s[i] == '\n' {
            if i > start {
                lines := lines + [s[start..i]];
            }
            start := i + 1;
        }
        i := i + 1;
    }
}

method SplitBySpace(s: string) returns (parts: seq<string>)
{
    parts := [];
    var start := 0;
    var i := 0;
    while i <= |s|
        invariant 0 <= start <= i <= |s|
    {
        if i == |s| || s[i] == ' ' {
            if i > start {
                parts := parts + [s[start..i]];
            }
            start := i + 1;
        }
        i := i + 1;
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

method ParseIntArray(parts: seq<string>) returns (numbers: seq<int>)
{
    numbers := [];
    var i := 0;
    while i < |parts|
        invariant 0 <= i <= |parts|
        invariant |numbers| == i
    {
        var num := StringToInt(parts[i]);
        numbers := numbers + [num];
        i := i + 1;
    }
}