method solve(n: int, m: int) returns (result: int)
    requires 1 <= n <= 100
    requires 2 <= m <= 100
{
    var socks := n;
    var day := 0;
    
    while socks > 0
    {
        socks := socks - 1;
        day := day + 1;
        if day % m == 0 {
            socks := socks + 1;
        }
    }
    
    result := day;
}