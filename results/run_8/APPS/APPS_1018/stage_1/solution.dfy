method solve() returns (result: int)
  decreases *
{
  result := 0;
  var i := 0;
  while i < 10
    decreases *
  {
    result := result + i;
    i := i + 1;
  }
}