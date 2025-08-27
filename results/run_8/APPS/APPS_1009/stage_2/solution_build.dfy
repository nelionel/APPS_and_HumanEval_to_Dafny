method solve(input: string) returns (result: string)
    requires |input| > 0
    requires '\n' in input
    requires ValidInput(input)
    ensures |result| > 0
    ensures IsNumericString(result)
    ensures ValidSolution(input, result)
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
        invariant forall x :: 0 <= x < j ==> L[x] == StringToInt(secondLine[x])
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
        invariant forall x :: 0 <= x < idx ==> R[x] == 0
    {
        R[idx] := 0;
        idx := idx + 1;
    }
    
    while i < n
        invariant 0 <= i <= n
        invariant 0 <= p < k
        invariant z == 1 || z == -1
        invariant DistributionInvariant(R, L, n, k, i, p, z)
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
        invariant forall x :: 0 <= x < m ==> R[x] <= maxVal
        invariant exists x :: 0 <= x < k && R[x] == maxVal
    {
        if R[m] > maxVal {
            maxVal := R[m];
        }
        m := m + 1;
    }
    
    result := IntToString(maxVal);
}

predicate ValidInput(input: string)
{
    var lines := SplitLines(input);
    |lines| >= 2