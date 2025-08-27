method solve(n: int, a: seq<int>) returns (result: int)
    requires |a| == n
    requires n >= 2
{
    // Convert to prefix sums
    var prefixSum := new int[n];
    prefixSum[0] := a[0];
    var i := 1;
    while i < n
    {
        prefixSum[i] := prefixSum[i-1] + a[i];
        i := i + 1;
    }
    
    // Dynamic programming to find optimal score difference
    var ans := prefixSum[n-1];
    i := n - 2;
    while i >= 1
    {
        var newAns := prefixSum[i] - ans;
        if newAns > ans {
            ans := newAns;
        }
        i := i - 1;
    }
    
    result := ans;
}