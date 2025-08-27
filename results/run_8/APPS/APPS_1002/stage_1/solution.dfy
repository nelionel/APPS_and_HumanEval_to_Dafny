method solve(n: int, d: int, t: seq<int>) returns (result: int)
  requires n >= 1 && d >= 1
  requires |t| == n
  requires forall i :: 0 <= i < |t| ==> t[i] >= 1
{
  // Calculate sum of song times
  var sum_t := 0;
  var i := 0;
  while i < |t|
    invariant 0 <= i <= |t|
    invariant sum_t >= 0
  {
    sum_t := sum_t + t[i];
    i := i + 1;
  }
  
  // Calculate minimum time needed: sum of songs + rest periods (10 minutes each, except after last song)
  var s := sum_t + 10 * n - 10;
  
  if s > d {
    result := -1;
  } else {
    // Calculate maximum jokes: remaining time divided by 5 minutes per joke
    result := (d - sum_t) / 5;
  }
}