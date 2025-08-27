method solve(input: string) returns (result: string)
{
    // Parse the input number into digits
    var digits: seq<int> := [];
    var i := 0;
    while i < |input| && input[i] != '\n'
    {
        if '0' <= input[i] <= '9' {
            digits := digits + [input[i] as int - '0' as int];
        }
        i := i + 1;
    }

    var best := digits;
    var bestSum := sumDigits(best);

    // Try reducing each digit and setting following digits to 9
    i := |digits| - 1;
    while i >= 0
    {
        if digits[i] > 0 {
            var tmpCall1 := seq(|digits| - i - 1, _ => 9);
            var candidate := digits[..i] + [digits[i] - 1] + tmpCall1;
            var candidateSum := sumDigits(candidate);
            if candidateSum > bestSum {
                best := candidate;
                bestSum := candidateSum;
            }
        }
        i := i - 1;
    }

    // Convert back to string, removing leading zeros
    result := "";
    var started := false;
    var j := 0;
    while j < |best|
    {
        if best[j] != 0 || started || j == |best| - 1 {
            result := result + [best[j] as char + '0' as char];
            started := true;
        }
        j := j + 1;
    }
    
    // Add newline at the end
    result := result + "\n";
}

function sumDigits(digits: seq<int>): int
{
    if |digits| == 0 then 0 else digits[0] + sumDigits(digits[1..])
}