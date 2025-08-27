method solve(n: int) returns (result: int)
  requires n >= 1
{
  if n % 3 == 0 {
    result := 2 * (n / 3);
  } else {
    result := 2 * (n / 3) + 1;
  }
}