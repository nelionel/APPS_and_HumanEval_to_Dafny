method solve(input: string) returns (result: string)
    requires |input| > 0
    ensures result == "Yes\n" || result == "No\n"
    ensures result == "Yes\n" <==> (
        var lines := splitLines(input);
        |lines| >= 3 &&
        var n := parseInt(lines[0]);
        n >= 2 &&
        var a := parseIntArray(lines[1]);
        var b := parseIntArray(lines[2]);
        |a| == n && |b| == n &&
        a[0] == b[0] && a[n-1] == b[n-1] &&
        (var dif_a := computeDifferences(a);
         var dif_b := computeDifferences(b);
         multiset(dif_a) == multiset(dif_b))
    )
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
    var dif_a := computeDifferences(a);
    var dif_b := computeDifferences(b);

    // Compare multisets of differences
    if multiset(dif_a) == multiset(dif_b) {
        return "Yes\n";
    } else {
        return "No\n";
    }
}

function computeDifferences(arr: seq<int>): seq<int>
    requires |arr| >= 2
    ensures |computeDifferences(arr)| == |arr| - 1
    ensures forall i :: 0 <= i < |arr| - 1 ==> computeDifferences(arr)[i] == arr[i+1] - arr[i]
{
    if |arr| <= 1 then []
    else [arr[1] - arr[0]] + computeDifferences(arr[1..])
}

function splitLines(input: string): seq<string>
    ensures |splitLines(input)| >= 1

function parseInt(s: string): int

function parseIntArray(s: string): seq<int>