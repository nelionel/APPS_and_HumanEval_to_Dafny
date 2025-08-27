method solve(input: string) returns (result: string) {
    var tokens := splitString(input, ' ');
    
    var n := |tokens|;
    var a := new int[n];
    
    var i := 0;
    while i < n {
        a[i] := parseInt(tokens[i]);
        i := i + 1;
    }
    
    result := "";
}

function splitString(s: string, delimiter: char): seq<string> {
    splitStringHelper(s, delimiter, 0, [])
}

function splitStringHelper(s: string, delimiter: char, start: int, acc: seq<string>): seq<string> {
    if start >= |s| then
        if start == |s| then acc else acc + [s[start..]]
    else
        var pos := findChar(s, delimiter, start);
        if pos == -1 then
            acc + [s[start..]]
        else
            var token := s[start..pos];
            splitStringHelper(s, delimiter, pos + 1, acc + [token])
}

function findChar(s: string, c: char, start: int): int {
    if start >= |s| then -1
    else if s[start] == c then start
    else findChar(s, c, start + 1)
}

function parseInt(s: string): int {
    if |s| == 0 then 0
    else if s[0] == '-' then -parsePositiveInt(s[1..])
    else parsePositiveInt(s)
}

function parsePositiveInt(s: string): int {
    if |s| == 0 then 0
    else parsePositiveIntHelper(s, 0, 0)
}

function parsePositiveIntHelper(s: string, index: int, acc: int): int {
    if index >= |s| then acc
    else
        var digit := s[index] as int - '0' as int;
        parsePositiveIntHelper(s, index + 1, acc * 10 + digit)
}