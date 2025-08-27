function gcd(a: int, b: int): int
  requires a >= 0 && b >= 0 && (a > 0 || b > 0)
  decreases if b == 0 then 0 else b
{
  if b == 0 then a
  else gcd(b, a % b)
}

function intToString(n: int): string
  requires n >= 0
{
  if n == 0 then "0"
  else if n < 10 then [('0' as int + n) as char]
  else intToString(n / 10) + intToString(n % 10)
}

predicate isProperIrreducible(a: int, b: int)
{
  a > 0 && b > 0 && a < b && gcd(a, b) == 1
}

method parseInt(s: string) returns (result: int)
  requires |s| > 0
  requires exists i :: 0 <= i < |s| && '0' <= s[i] <= '9'
  ensures result > 0
{
  result := 0;
  var i := 0;
  while i < |s|
    invariant 0 <= i <= |s|
    invariant result >= 0
  {
    if '0' <= s[i] <= '9' {
      result := result * 10 + (s[i] as int - '0' as int);
    }
    i := i + 1;
  }
  if result == 0 {
    result := 1;
  }
}

method solve(input: string) returns (result: string)
  requires |input| > 0
  requires exists i :: 0 <= i < |input| && '0' <= input[i] <= '9'
  ensures |result| >= 3
  ensures exists a, b, n :: 
    n >= 3 && a + b == n &&
    a > 0 && b > 0 && a < b && 
    gcd(a, b) == 1 && 
    result == intToString(a) + " " + intToString(b)
  ensures exists a,