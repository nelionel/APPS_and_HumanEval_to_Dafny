method solve(n: int, a: seq<int>, b: seq<int>) returns (result: string)
    requires |a| == n && |b| == n && n >= 2
{
    // Check if first and last elements match
    if a[0] != b[0] || a[n-1] != b[n-1] {
        return "No";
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
        return "Yes";
    } else {
        return "No";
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