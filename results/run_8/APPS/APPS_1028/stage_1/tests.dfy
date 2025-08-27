method solve(input: string) returns (output: string)
{
  // Parse input "n m\n"
  var lines := SplitLines(input);
  if |lines| == 0 {
    output := "";
    return;
  }
  var parts := SplitSpaces(lines[0]);
  if |parts| < 2 {
    output := "";
    return;
  }
  
  var n := StringToInt(parts[0]);
  var m := StringToInt(parts[1]);
  
  if m < 1 || m > n {
    output := "";
    return;
  }
  
  var minFriends, maxFriends := solve(n, m);
  output := IntToString(minFriends) + " " + IntToString(maxFriends) + "\n";
}

method {:test} Test1()
{
  var result := solve("5 1\n");
  expect result == "10 10\n";
}

method {:test} Test2()
{
  var result := solve("3 2\n");
  expect result == "1 1\n";
}

method {:test} Test3()
{
  var result := solve("6 3\n");
  expect result == "3 6\n";
}

method {:test} Test4()
{
  var result := solve("5 3\n");
  expect result == "2 3\n";
}

method {:test} Test5()
{
  var result := solve("10 2\n");
  expect result == "20 36\n";
}

method {:test} Test6()
{
  var result := solve("10 6\n");
  expect result == "4 10\n";
}

method {:test} Test7()
{
  var result := solve("1000000000 1\n");
  expect result == "499999999500000000 499999999500000000\n";
}

method {:test} Test8()
{
  var result := solve("5000000 12\n");
  expect result == "1041664166668 12499942500066\n";
}

method {:test} Test9()
{
  var result := solve("1833 195\n");
  expect result == "7722 1342341\n";
}

method {:test} Test10()
{
  var result := solve("1000000000 1000000000\n");
  expect result == "0 0\n";
}

method {:test} Test11()
{
  var result := solve("1000000000 1000000\n");
  expect result == "499500000000 499000500499500000\n";
}

method {:test} Test12()
{
  var result := solve("1000000000 32170\n");
  expect result == "15541930838100 499967831017438365\n";
}

method {:test} Test13()
{
  var result := solve("1000000 1000\n");
  expect result == "499500000 499000999500\n";
}

method {:test} Test14()
{
  var result := solve("1234 1123\n");
  expect result == "111 6216\n";
}

method {:test} Test15()
{
  var result := solve("599222887 298488\n");
  expect result == "601178656545 179355218158217800\n";
}

method {:test} Test16()
{
  var result := solve("999999999 500000000\n");
  expect result == "499999999 124999999750000000\n";
}

method {:test} Test17()
{
  var result := solve("1000000000 384842119\n");
  expect result == "845473643 189209609585784021\n";
}

method {:test} Test18()
{
  var result := solve("1000000000 2\n");
  expect result == "249999999500000000 499999998500000001\n";
}

method {:test} Test19()
{
  var result := solve("1000000000 999999999\n");
  expect result == "1 1\n";
}

// Helper methods for string parsing (implementation needed but not shown for brevity)
method SplitLines(s: string) returns (lines: seq<string>)
method SplitSpaces(s: string) returns (parts: seq<string>)
method StringToInt(s: string) returns (n: int)
method IntToString(n: int) returns (s: string)