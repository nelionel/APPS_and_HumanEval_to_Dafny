method solve(n: int, v: int) returns (result: int)
    requires 2 <= n <= 100
    requires 1 <= v <= 100
{
    var req := n - 1;
    
    if req <= v {
        result := req;
    } else {
        var total := v;
        var remaining := req - v;
        var x := 0;
        while x < remaining {
            total := total + 2 + x;
            x := x + 1;
        }
        result := total;
    }
}