function gcd(a: int, b: int): int
  requires a > 0 && b > 0
  decreases a + b
{
  if a % b == 0 then b
  else gcd(b, a % b)
}

method solve(n: int) returns (result: (int, int))
  requires n >= 3
{
  var i := 0;
  while i <= n
    invariant 0 <= i <= n + 1
  {
    var num := n - i;
    if num > 0 && num < i && gcd(num, i) == 1 {
      return (num, i);
    }
    i := i + 1;
  }
  // This should never happen given the problem constraints
  return (1, n - 1);
}