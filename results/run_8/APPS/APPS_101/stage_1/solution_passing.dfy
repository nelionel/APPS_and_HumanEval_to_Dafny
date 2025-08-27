method solve(input: string) returns (result: string) {
  var lines := SplitLines(input);
  if |lines| < 3 {
    result := "NO\n";
    return;
  }
  
  var n := StringToInt(lines[0]);
  var a := StringToInt(lines[1]);
  var b := StringToInt(lines[2]);
  
  if n < 0 || a <= 0 || b <= 0 {
    result := "NO\n";
    return;
  }
  
  // Try to find x and y such that x*a + y*b = n, with x,y >= 0
  var found := false;
  var bestX := 0;
  var bestY := 0;
  
  var x := 0;
  while x * a <= n {
    var remaining := n - x * a;
    if remaining % b == 0 {
      var y := remaining / b;
      found := true;
      bestX := x;
      bestY := y;
      break;
    }
    x := x + 1;
  }
  
  if found {
    var tmpCall1 := IntToString(bestX);
    var tmpCall2 := IntToString(bestY);
    result := "YES\n" + tmpCall1 + " " + tmpCall2 + "\n";
  } else {
    result := "NO\n";
  }
}

function SplitLines(s: string): seq<string> {
  if |s| == 0 then []
  else SplitLinesHelper(s, 0, [])
}

function SplitLinesHelper(s: string, start: int, acc: seq<string>): seq<string> {
  if start >= |s| then acc
  else
    var end := FindNewline(s, start);
    if end == -1 then acc + [s[start..]]
    else SplitLinesHelper(s, end + 1, acc + [s[start..end]])
}

function FindNewline(s: string, start: int): int {
  if start >= |s| then -1
  else if s[start] == '\n' then start
  else FindNewline(s, start + 1)
}

function StringToInt(s: string): int {
  if |s| == 0 then 0
  else StringToIntHelper(s, 0, 0)
}

function StringToIntHelper(s: string, pos: int, acc: int): int {
  if pos >= |s| || s[pos] == '\n' then acc
  else if '0' <= s[pos] <= '9' then
    StringToIntHelper(s, pos + 1, acc * 10 + (s[pos] as int - '0' as int))
  else acc
}

function IntToString(n: int): string {
  if n == 0 then "0"
  else if n < 0 then "-" + IntToStringHelper(-n, "")
  else IntToStringHelper(n, "")
}

function IntToStringHelper(n: int, acc: string): string {
  if n == 0 then acc
  else IntToStringHelper(n / 10, [(n % 10 + '0' as int) as char] + acc)
}