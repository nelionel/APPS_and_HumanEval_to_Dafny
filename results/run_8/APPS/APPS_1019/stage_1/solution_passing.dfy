function gcd(a: int, b: int): int
  requires a > 0 && b > 0
  decreases a + b
{
  if a % b == 0 then b
  else gcd(b, a % b)
}

function intToString(n: int): string
  requires n >= 0
{
  if n == 0 then "0"
  else if n < 10 then [('0' as int + n) as char]
  else intToString(n / 10) + intToString(n % 10)
}

method parseInt(s: string) returns (result: int)
  requires |s| > 0
{
  result := 0;
  var i := 0;
  while i < |s| && '0' <= s[i] <= '9'
    invariant 0 <= i <= |s|
  {
    result := result * 10 + (s[i] as int - '0' as int);
    i := i + 1;
  }
}

method solve(input: string) returns (result: string)
  requires |input| > 0
{
  var n := parseInt(input);

  // Start from the middle and work outward
  var mid := n / 2;
  var i := mid;
  
  while i >= 1
    invariant 1 <= i || i == 0
  {
    var j := n - i;
    if j > 0 && gcd(i, j) == 1 {
      var tmpCall1 := intToString(i);
      var tmpCall2 := intToString(j);
      result := tmpCall1 + " " + tmpCall2 + "\n";
      return;
    }
    i := i - 1;
  }

  // Fallback (should not happen for valid inputs)
  var tmpCall3 := intToString(n-1);
  result := "1 " + tmpCall3 + "\n";
}