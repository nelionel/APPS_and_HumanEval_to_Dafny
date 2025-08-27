method solve(input: string) returns (result: string)
  requires |input| >= 2 && input[|input|-1] == '\n'
{
  // Parse the integer from the input string (removing the newline)
  var n_str := input[..|input|-1];
  var n := 0;
  var i := 0;
  while i < |n_str|
    invariant 0 <= i <= |n_str|
  {
    n := n * 10 + (n_str[i] as int - '0' as int);
    i := i + 1;
  }
  
  // Apply the original logic
  var answer: int;
  if n % 3 == 0 {
    answer := 2 * (n / 3);
  } else {
    answer := 2 * (n / 3) + 1;
  }
  
  // Convert result back to string with newline
  if answer == 0 {
    result := "0\n";
  } else {
    var digits: seq<char> := [];
    var temp := answer;
    while temp > 0
      invariant temp >= 0
      decreases temp
    {
      digits := [('0' as int + temp % 10) as char] + digits;
      temp := temp / 10;
    }
    var tmpCall1 := seq_to_string(digits);
    result := tmpCall1 + "\n";
  }
}

function seq_to_string(chars: seq<char>): string
{
  if |chars| == 0 then ""
  else [chars[0]] + seq_to_string(chars[1..])
}