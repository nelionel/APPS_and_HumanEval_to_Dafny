method {:test} Test1() {
  var result := solve("17 5 2\n");
  expect result == "<< 3 4 (5) 6 7 >> ";
}

method {:test} Test2() {
  var result := solve("6 5 2\n");
  expect result == "<< 3 4 (5) 6 ";
}

method {:test} Test3() {
  var result := solve("6 1 2\n");
  expect result == "(1) 2 3 >> ";
}

method {:test} Test4() {
  var result := solve("6 2 2\n");
  expect result == "1 (2) 3 4 >> ";
}

method {:test} Test5() {
  var result := solve("9 6 3\n");
  expect result == "<< 3 4 5 (6) 7 8 9 ";
}

method {:test} Test6() {
  var result := solve("10 6 3\n");
  expect result == "<< 3 4 5 (6) 7 8 9 >> ";
}

method {:test} Test7() {
  var result := solve("8 5 4\n");
  expect result == "1 2 3 4 (5) 6 7 8 ";
}

method {:test} Test8() {
  var result := solve("100 10 20\n");
  expect result == "1 2 3 4 5 6 7 8 9 (10) 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 >> ";
}

method {:test} Test9() {
  var result := solve("100 25 11\n");
  expect result == "<< 14 15 16 17 18 19 20 21 22 23 24 (25) 26 27 28 29 30 31 32 33 34 35 36 >> ";
}

method {:test} Test10() {
  var result := solve("5 2 1\n");
  expect result == "1 (2) 3 >> ";
}

method {:test} Test11() {
  var result := solve("5 3 1\n");
  expect result == "<< 2 (3) 4 >> ";
}

method {:test} Test12() {
  var result := solve("79 35 12\n");
  expect result == "<< 23 24 25 26 27 28 29 30 31 32 33 34 (35) 36 37 38 39 40 41 42 43 44 45 46 47 >> ";
}

method {:test} Test13() {
  var result := solve("100 99 5\n");
  expect result == "<< 94 95 96 97 98 (99) 100 ";
}

method {:test} Test14() {
  var result := solve("100 99 15\n");
  expect result == "<< 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 (99) 100 ";
}

method {:test} Test15() {
  var result := solve("100 100 17\n");
  expect result == "<< 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 (100) ";
}

method {:test} Test16() {
  var result := solve("100 35 28\n");
  expect result == "<< 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 (35) 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 >> ";
}

method {:test} Test17() {
  var result := solve("100 46 38\n");
  expect result == "<< 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 (46) 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 >> ";
}

method {:test} Test18() {
  var result := solve("100 46 48\n");
  expect result == "1 2 3 4 5 6 7 8 9 10 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 (46) 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 >> ";
}

method {:test} Test19() {
  var result := solve("100 10 100\n");
  expect result == "1 2 3 4 5 6 7 8 9 (10) 11 12 13 14 15 16 17 18 19 20 21 22 23 24 25 26 27 28 29 30 31 32 33 34 35 36 37 38 39 40 41 42 43 44 45 46 47 48 49 50 51 52 53 54 55 56 57 58 59 60 61 62 63 64 65 66 67 68 69 70 71 72 73 74 75 76 77 78 79 80 81 82 83 84 85 86 87 88 89 90 91 92 93 94 95 96 97 98 99 100 ";
}

method {:test} Test20() {
  var result := solve("3 1 1\n");
  expect result == "(1) 2 >> ";
}

method solve(input: string) returns (result: string)
{
  // Parse the input string to extract n, p, k
  var parts := [];
  var current := "";
  var i := 0;
  
  while i < |input|
  {
    if input[i] == ' ' || input[i] == '\n' {
      if |current| > 0 {
        parts := parts + [current];
        current := "";
      }
    } else {
      current := current + [input[i]];
    }
    i := i + 1;
  }
  
  if |current| > 0 {
    parts := parts + [current];
  }
  
  // Convert strings to integers
  var n := stringToInt(parts[0]);
  var p := stringToInt(parts[1]);
  var k := stringToInt(parts[2]);
  
  // Call the original solve method
  result := solveOriginal(n, p, k);
}

function stringToInt(s: string): int
{
  if |s| == 0 then 0
  else stringToIntHelper(s, 0, 0)
}

function stringToIntHelper(s: string, index: int, acc: int): int
{
  if index >= |s| then acc
  else 
    var digit := (s[index] as int) - ('0' as int);
    stringToIntHelper(s, index + 1, acc * 10 + digit)
}