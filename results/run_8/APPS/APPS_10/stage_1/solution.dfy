method solve(n: nat) returns (minDays: nat, maxDays: nat)
{
    var r := n % 7;
    var d := n / 7;
    
    minDays := 2 * d + (if r > 5 then r - 5 else 0);
    maxDays := 2 * d + (if r < 2 then r else 2);
}