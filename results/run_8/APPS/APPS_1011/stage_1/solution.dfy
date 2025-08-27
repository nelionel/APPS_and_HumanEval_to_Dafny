method solve(n: int) returns (result: string)
    requires n >= 0
    ensures |result| >= 1
{
    result := int_to_string(n);
}

function int_to_string(n: int): string
    requires n >= 0
    ensures |int_to_string(n)| >= 1
{
    if n < 10 then [(48 + n) as char]
    else int_to_string(n / 10) + [(48 + (n % 10)) as char]
}