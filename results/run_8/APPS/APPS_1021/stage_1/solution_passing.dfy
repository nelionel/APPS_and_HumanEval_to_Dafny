method solve(input: string) returns (result: string)
{
    var lines := splitLines(input);
    if |lines| < 3 {
        return "No\n";
    }
    
    var n := parseInt(lines[0]);
    if n < 2 {
        return "No\n";
    }
    
    var a := parseIntArray(lines[1]);
    var b := parseIntArray(lines[2]);
    
    if |a| != n || |b| != n {
        return "No\n";
    }
    
    // Check if first and last elements match
    if a[0] != b[0] || a[n-1] != b[n-1] {
        return "No\n";
    }

    // Compute differences between adjacent elements
    var dif_a: seq<int> := [];
    var dif_b: seq<int> := [];

    var i := 0;
    while i < n - 1
        invariant 0 <= i <= n - 1
        invariant |dif_a| == i && |dif_b| == i
    {
        dif_a := dif_a + [a[i+1] - a[i]];
        dif_b := dif_b + [b[i+1] - b[i]];
        i := i + 1;
    }

    // Sort both difference arrays
    var sorted_dif_a := sortArray(dif_a);
    var sorted_dif_b := sortArray(dif_b);

    // Compare sorted arrays
    if sorted_dif_a == sorted_dif_b {
        return "Yes\n";
    } else {
        return "No\n";
    }
}

method splitLines(input: string) returns (lines: seq<string>)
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
    
    if current != "" {
        lines := lines + [current];
    }
}

method parseInt(s: string) returns (n: int)
{
    n := 0;
    var i := 0;
    var negative := false;
    
    if |s| > 0 && s[0] == '-' {
        negative := true;
        i := 1;
    }
    
    while i < |s|
        invariant 0 <= i <= |s|
    {
        if '0' <= s[i] <= '9' {
            n := n * 10 + (s[i] as int) - ('0' as int);
        }
        i := i + 1;
    }
    
    if negative {
        n := -n;
    }
}

method parseIntArray(s: string) returns (arr: seq<int>)
{
    arr := [];
    var current := "";
    var i := 0;
    
    while i < |s|
        invariant 0 <= i <= |s|
    {
        if s[i] == ' ' {
            if current != "" {
                var num := parseInt(current);
                arr := arr + [num];
                current := "";
            }
        } else {
            current := current + [s[i]];
        }
        i := i + 1;
    }
    
    if current != "" {
        var num := parseInt(current);
        arr := arr + [num];
    }
}

method sortArray(arr: seq<int>) returns (sorted: seq<int>)
    ensures multiset(sorted) == multiset(arr)
{
    sorted := arr;
    var i := 0;
    while i < |sorted|
        invariant 0 <= i <= |sorted|
        invariant multiset(sorted) == multiset(arr)
    {
        var j := i + 1;
        while j < |sorted|
            invariant i < j <= |sorted|
            invariant multiset(sorted) == multiset(arr)
        {
            if sorted[i] > sorted[j] {
                var temp := sorted[i];
                sorted := sorted[i := sorted[j]][j := temp];
            }
            j := j + 1;
        }
        i := i + 1;
    }
}