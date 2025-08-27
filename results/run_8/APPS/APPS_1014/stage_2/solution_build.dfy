method solve(input: string) returns (result: string)
    requires |input| > 0
    requires exists i :: 0 <= i < |input| && '0' <= input[i] <= '9'
    ensures var n := ParseInt(TrimWhitespace(input));
            n >= 2 ==> (
                if n % 2 == 1 then
                    result == "black\n"
                else
                    result == "white\n1 2\n"
            )
{
    var trimmed := TrimWhitespace(input);
    var n := ParseInt(trimmed);
    if n % 2 == 1 {
        result := "black\n";
    } else {
        result := "white\n1 2\n";
    }
}

function TrimWhitespace(s: string): string
    decreases |s|
{
    if |s| == 0 then s
    else if s[0] == ' ' || s[0] == '\n' || s[0] == '\t' || s[0] == '\r' then 
        TrimWhitespace(s[1..])
    else if s[|s|-1] == ' ' || s[|s|-1] == '\n' || s[|s|-1] == '\t' || s[|s|-1] == '\r' then 
        TrimWhitespace(s[..|s|-1])
    else s
}

function ParseInt(s: string): int
    requires exists i :: 0 <= i < |s| && '0' <= s[i] <= '9'
    ensures ParseInt(s) >= 0
{
    ParseIntHelper(s, 0)
}

function ParseIntHelper(s: string, acc: int): int
    requires acc >= 0
    ensures ParseIntHelper(s, acc) >= acc
    decreases |s|
{
    if |s| == 0 then acc
    else if '0' <= s[0] <= '9' then 
        ParseIntHelper(s[1..], acc * 10 + (s[0] as int - '0' as int))
    else acc
}