method solve(input: string) returns (result: string)
  requires |input| >= 2 && input[|input|-1] == '\n'
  requires forall i :: 0 <= i < |input|-1 ==> '0' <= input[i] <= '9'
  requires |input| >= 3  // At least one digit plus newline
  requires parse_int(input[..|input|-1]) >= 1 && parse_int(input[..|input|-1]) <= 1000000000
  ensures |result| >= 2 && result[|result|-1] == '\n'
  ensures exists answer: int :: answer >= 1 && result == int_to_string(answer) + "\n" &&
    (exists n: int :: n >= 1 && n == parse_int(input[..|input|-1]) &&
      ((n % 3 == 0 && answer == 2 * (n / 3)) ||
       (n % 3 != 0 && answer == 2 * (n / 3) + 1)))
  ensures parse_int(input[..|input|-1]) == 1 ==> result == "1\n"
  ensures parse_int(input[..|input|-1]) == 2 ==> result == "1\n" 
  ensures parse_int(input[..|input|-1]) == 3 ==> result == "2\n"
  ensures parse_int(input[..|input|-1]) == 4 ==> result == "3\n"
{
  var n_str := input[..|input|-1];
  var n := parse_int(n_str);
  
  var answer: int;
  if n % 3 == 0 {
    answer := 2 * (n / 3);
  } else {
    answer := 2 * (n / 3) + 1;
  }
  
  result := int_to_string(answer) + "\n";
}

function parse_int(s: string): int
  requires |s| > 0
  requires forall i :: 0 <= i < |s| ==> '0' <= s[i] <= '9'
  ensures parse_int(s) >= 0
{
  if |s| == 1 then
    s[0] as int - '0' as int
  else
    parse_int(s[..|s|-1]) * 10 + (s[|s|-1] as int - '0' as int)
}

function int_to_string(n: int): string
  requires n >= 0
  ensures |int_to_string(n)| > 0
  ensures n == 0 ==> int_to_string(n) == "0"
  ensures n > 0 ==> forall i :: 0 <= i < |int_to_string(n)| ==> '0' <= int_to_string(n)[i] <= '9'
  decreases n
{
  if n == 0 then "0"
  else if n < 10 then [('0' as int + n) as char]
  else int_to_string(n / 10) + [('0' as int