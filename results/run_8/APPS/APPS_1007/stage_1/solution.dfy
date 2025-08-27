function solve(n: nat): seq<char>
  requires n >= 0
  ensures |solve(n)| > 0
{
  if n == 0 then "0"
  else if n < 10 then [('0' as int + n) as char]
  else solve(n / 10) + solve(n % 10)
}