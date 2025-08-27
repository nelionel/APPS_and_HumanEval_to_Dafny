method solve(n: int, m: int, ta: int, tb: int, k: int, a: seq<int>, b: seq<int>) returns (result: int)
{
    if k >= n || k >= m {
        return -1;
    }

    var r := 0;
    var bi := 0;
    
    var i := 0;
    while i <= k {
        var c := a[i] + ta;
        
        while bi < m && b[bi] < c {
            bi := bi + 1;
        }
        
        if bi + (k - i) >= m {
            return -1;
        }
        
        var t := b[bi + (k - i)] + tb;
        if r < t {
            r := t;
        }
        
        i := i + 1;
    }
    
    return r;
}