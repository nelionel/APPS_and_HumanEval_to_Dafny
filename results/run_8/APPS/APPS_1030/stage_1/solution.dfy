method solve(n: int, p: int, k: int) returns (result: string)
  requires 3 <= n <= 100
  requires 1 <= p <= n
  requires 1 <= k <= n
  ensures |result| >= 0
{
  var navigation := "";
  
  // Add "<<" if needed
  if (p - k) > 1 {
    navigation := navigation + "<< ";
  }
  
  // Add pages before current page
  var i := p - k;
  while i < p
    decreases p - i
  {
    if i > 0 {
      var tmpCall1 := intToString(i);
      navigation := navigation + tmpCall1 + " ";
    }
    i := i + 1;
  }
  
  // Add current page in parentheses
  var tmpCall2 := intToString(p);
  navigation := navigation + "(" + tmpCall2 + ") ";
  
  // Add pages after current page
  i := p + 1;
  while i <= p + k
    decreases (p + k + 1) - i
  {
    if i <= n {
      var tmpCall3 := intToString(i);
      navigation := navigation + tmpCall3 + " ";
    }
    i := i + 1;
  }
  
  // Add ">>" if needed
  if (p + k) < n {
    navigation := navigation + ">> ";
  }
  
  result := navigation;
}

function intToString(x: int): string
  decreases if x >= 0 then x else -x
{
  if x == 0 then "0"
  else if x > 0 then intToStringHelper(x, "")
  else "-" + intToStringHelper(-x, "")
}

function intToStringHelper(x: int, acc: string): string
  requires x > 0
  decreases x
{
  if x < 10 then
    [('0' as int + x) as char] + acc
  else
    intToStringHelper(x / 10, [('0' as int + (x % 10)) as char] + acc)
}