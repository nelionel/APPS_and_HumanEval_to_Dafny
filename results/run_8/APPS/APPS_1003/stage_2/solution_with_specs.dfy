method solve(n: int, m: int) returns (result: int)
    requires 1 <= n <= 100
    requires 2 <= m <= 100
    ensures result > 0
    ensures result >= n
    ensures result == calculateDays(n, m)
    ensures forall day :: 1 <= day < result ==> socksAt(n, m, day) > 0
    ensures socksAt(n, m, result) == 0
{
    var socks := n;
    var day := 0;
    
    while socks > 0
        invariant day >= 0
        invariant socks >= 0
        invariant socks == socksAt(n, m, day)
        invariant day + socks >= n
        decreases socks
    {
        socks := socks - 1;
        day := day + 1;
        if day % m == 0 {
            socks := socks + 1;
        }
    }
    
    result := day;
}

function socksAt(n: int, m: int, day: int): int
    requires 1 <= n <= 100
    requires 2 <= m <= 100
    requires day >= 0
    decreases day
{
    if day == 0 then n
    else 
        var prevSocks := socksAt(n, m, day - 1);
        if prevSocks == 0 then 0
        else 
            var afterWearing := prevSocks - 1;
            if day % m == 0 then afterWearing + 1
            else afterWearing
}

function calculateDays(n: int, m: int): int
    requires 1 <= n <= 100
    requires 2 <= m <= 100
    ensures calculateDays(n, m) > 0
    ensures forall day :: 1 <= day < calculateDays(n, m) ==> socksAt(n, m, day) > 0
    ensures socksAt(n, m, calculateDays(n, m)) == 0
    decreases n
{
    findLastDay(n, m, 1)
}

function findLastDay(n: int, m: int, day: int): int
    requires 1 <= n <= 100
    requires 2 <= m <= 100
    requires day >= 1
    ensures findLastDay(n, m, day) >= day
    ensures forall d :: day <= d < findLastDay(n, m, day) ==> socksAt(n, m, d) > 0
    ensures socksAt(n, m, findLastDay(n, m, day)) == 0
    decreases 200 - day + socksAt(n, m, day - 1)
{
    if socksAt(n, m, day) == 0 then day
    else findLastDay(n, m, day + 1)
}