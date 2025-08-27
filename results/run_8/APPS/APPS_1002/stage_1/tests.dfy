method solve(input: string) returns (output: string)
{
  // Parse input string
  var lines := SplitLines(input);
  if |lines| < 2 {
    output := "-1\n";
    return;
  }
  
  var firstLine := SplitSpaces(lines[0]);
  if |firstLine| < 2 {
    output := "-1\n";
    return;
  }
  
  var n := StringToInt(firstLine[0]);
  var d := StringToInt(firstLine[1]);
  
  if n < 1 || d < 1 {
    output := "-1\n";
    return;
  }
  
  var secondLine := SplitSpaces(lines[1]);
  if |secondLine| != n {
    output := "-1\n";
    return;
  }
  
  var t := seq(n, i requires 0 <= i < n => StringToInt(secondLine[i]));
  
  // Check preconditions
  if !(forall i :: 0 <= i < |t| ==> t[i] >= 1) {
    output := "-1\n";
    return;
  }
  
  var result := SolveCore(n, d, t);
  output := IntToString(result) + "\n";
}

method SolveCore(n: int, d: int, t: seq<int>) returns (result: int)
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

// Helper methods for string parsing
method SplitLines(s: string) returns (lines: seq<string>)
method SplitSpaces(s: string) returns (parts: seq<string>)
method StringToInt(s: string) returns (n: int)
method IntToString(n: int) returns (s: string)

method {:test} Test1()
{
  var result := solve("3 30\n2 2 1\n");
  expect result == "5\n";
}

method {:test} Test2()
{
  var result := solve("3 20\n2 1 1\n");
  expect result == "-1\n";
}

method {:test} Test3()
{
  var result := solve("50 10000\n5 4 10 9 9 6 7 7 7 3 3 7 7 4 7 4 10 10 1 7 10 3 1 4 5 7 2 10 10 10 2 3 4 7 6 1 8 4 7 3 8 8 4 10 1 1 9 2 6 1\n");
  expect result == "1943\n";
}

method {:test} Test4()
{
  var result := solve("50 10000\n4 7 15 9 11 12 20 9 14 14 10 13 6 13 14 17 6 8 20 12 10 15 13 17 5 12 13 11 7 5 5 2 3 15 13 7 14 14 19 2 13 14 5 15 3 19 15 16 4 1\n");
  expect result == "1891\n";
}

method {:test} Test5()
{
  var result := solve("100 9000\n5 2 3 1 1 3 4 9 9 6 7 10 10 10 2 10 6 8 8 6 7 9 9 5 6 2 1 10 10 9 4 5 9 2 4 3 8 5 6 1 1 5 3 6 2 6 6 6 5 8 3 6 7 3 1 10 9 1 8 3 10 9 5 6 3 4 1 1 10 10 2 3 4 8 10 10 5 1 5 3 6 8 10 6 10 2 1 8 10 1 7 6 9 10 5 2 3 5 3 2\n");
  expect result == "1688\n";
}

method {:test} Test6()
{
  var result := solve("100 8007\n5 19 14 18 9 6 15 8 1 14 11 20 3 17 7 12 2 6 3 17 7 20 1 14 20 17 2 10 13 7 18 18 9 10 16 8 1 11 11 9 13 18 9 20 12 12 7 15 12 17 11 5 11 15 9 2 15 1 18 3 18 16 15 4 10 5 18 13 13 12 3 8 17 2 12 2 13 3 1 13 2 4 9 10 18 10 14 4 4 17 12 19 2 9 6 5 5 20 18 12\n");
  expect result == "1391\n";
}

method {:test} Test7()
{
  var result := solve("39 2412\n1 1 1 1 1 1 26 1 1 1 99 1 1 1 1 1 1 1 1 1 1 88 7 1 1 1 1 76 1 1 1 93 40 1 13 1 68 1 32\n");
  expect result == "368\n";
}

method {:test} Test8()
{
  var result := solve("39 2617\n47 1 1 1 63 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 70 1 99 63 1 1 1 1 1 1 1 1 64 1 1\n");
  expect result == "435\n";
}

method {:test} Test9()
{
  var result := solve("39 3681\n83 77 1 94 85 47 1 98 29 16 1 1 1 71 96 85 31 97 96 93 40 50 98 1 60 51 1 96 100 72 1 1 1 89 1 93 1 92 100\n");
  expect result == "326\n";
}

method {:test} Test10()
{
  var result := solve("45 894\n1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 1 28 28 1 1 1 1 1 1 1 1 1 1 1 1 1 1 99 3 1 1\n");
  expect result == "139\n";
}

method {:test} Test11()
{
  var result := solve("10 100\n1 1 1 1 1 1 1 1 1 1\n");
  expect result == "18\n";
}