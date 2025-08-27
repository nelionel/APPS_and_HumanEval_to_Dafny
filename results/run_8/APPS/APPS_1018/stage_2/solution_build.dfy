method solve(input: string) returns (result: string)
  requires |input| > 0
  requires '\n' in input
  ensures |result| > 0
  ensures result[|result| - 1] == '\n'
  ensures exists pos :: 1 <= pos <= |result| - 1 && result[pos - 1] != '\n' && 
    (pos == |result| - 1 || result[pos] == '\n') &&
    forall i :: 0 <= i < pos ==> result[i] >= '0' && result[i] <= '9'
{
  var lines := splitLines(input);
  if |lines| < 2 {
    result := "1\n";
    return;
  }

  var n := parseInt(lines[0]);
  if n == 0 {
    result := "1\n";
    return;
  }

  var values := parseIntegers(lines[1]);
  if |values| != n {
    result := "1\n";
    return;
  }

  // Find which pen runs out first based on the weekly cycle
  var firstPen := computeFirstEmptyPen(values, n);
  var tmpCall1 := intToString(firstPen);
  result := tmpCall1 + "\n";
}

method computeFirstEmptyPen(pens: seq<int>, n: int) returns (firstPen: int)
  requires |pens| == n > 0
  requires forall i :: 0 <= i < |pens| ==> pens[i] > 0
  ensures 1 <= firstPen <= n
{
  // Simulate the pen usage with weekly cycle (6 working days, 1 rest day)
  var currentPens := pens;
  var day := 0;
  var penIndex := 0;
  
  while true
    decreases if exists i :: 0 <= i < |currentPens| && currentPens[i] == 0 
              then 0 
              else (var maxInk := max(currentPens); maxInk * 7 + 6)
    invariant |currentPens| == n
    invariant 0 <= penIndex < n
    invariant day >= 0
  {
    // Check if current pen is empty
    if currentPens[penIndex] == 0 {
      firstPen := penIndex + 1;
      return;
    }
    
    // Use ink if it's a working day (not Sunday)
    if day % 7 != 6 {
      currentPens := currentPens[penIndex := currentPens[penIndex] - 1];
    }
    
    day := day + 1;
    penIndex := (penIndex + 1) % n;
  }
}

function max(s: seq<int>): int
  requires |s| > 0
{
  if |s| == 1 then s[0]
  else if s[0] >= max(s[1..]) then s[0]
  else max(s[1..])
}

method splitLines(s: string) returns (lines: seq<string>)
  requires |s| >= 0