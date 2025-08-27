function parseNumber(s: string): int
    requires forall i :: 0 <= i < |s| ==> '0' <= s[i] <= '9'
    requires |s| > 0
{
    if |s| == 1 then s[0] as int - '0' as int
    else (s[0] as int - '0' as int) * pow10(|s|-1) + parseNumber(s[1..])
}

function pow10(n: int): int
    requires n >= 0
{
    if n == 0 then 1 else 10 * pow10(n-1)
}

function sumOfDigits(n: int): int
    requires n >= 0
{
    if n == 0 then 0
    else (n % 10) + sumOfDigits(n / 10)
}

function sumDigits(digits: seq<int>): int
    requires forall i :: 0 <= i < |digits| ==> 0 <= digits[i] <= 9
{
    if |digits| == 0 then 0
    else digits[0] + sumDigits(digits[1..])
}

function numberValue(digits: seq<int>): int
    requires forall i :: 0 <= i < |digits| ==> 0 <= digits[i] <= 9
{
    if |digits| == 0 then 0
    else digits[0] * pow10(|digits|-1) + numberValue(digits[1..])
}

predicate validCandidate(original: seq<int>, candidate: seq<int>, fromIndex: int)
    requires forall i :: 0 <= i < |original| ==> 0 <= original[i] <= 9
    requires forall i :: 0 <= i < |candidate| ==> 0 <= candidate[i] <= 9
    requires 0 <= fromIndex <= |original|
{
    |candidate| == |original| &&
    numberValue(candidate) <= numberValue(original) &&
    (fromIndex == |original| || 
     (exists k :: fromIndex <= k < |original| && 
      candidate[k] < original[k] &&
      forall j :: fromIndex <= j < k ==> candidate[j] == original[j] &&
      forall j :: k < j < |original| ==> candidate[j] == 9))
}

method solve(input: string) returns (result: string)
    requires |input| > 0
    requires input[|input|-1] == '\n'
    requires forall i :: 0 <= i < |input|-1 ==> '0' <= input[i] <= '9'
    requires |input| >= 2
    ensures |result| > 0
    ensures result[|result|-1] == '\n'
    ensures forall i :: 0 <= i < |result|-1 ==> '0' <= result[i] <= '9'
    ensures |result| >= 2
    ensures |result| == 2 || result[0] != '0'
    ensures parseNumber(result[..|result|-1]) <= parseNumber(input[..|input|-1])
    ensures forall y :: 0 < y <= parseNumber(