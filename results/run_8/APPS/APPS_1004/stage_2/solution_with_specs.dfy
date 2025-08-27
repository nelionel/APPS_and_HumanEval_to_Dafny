function SplitLines(s: string): seq<string>
function ParseInt(s: string): int
function ParseInts(s: string): seq<int>
function IntToString(n: int): string
function SeqToString(s: seq<int>): string
function Sum(s: seq<nat>): nat

// Key predicates for validation
predicate IsValidDay(events: seq<int>)
{
    |events| > 0 &&
    (forall j :: 0 <= j < |events| ==> events[j] != 0) &&
    IsValidDayHelper(events, 0, {}) &&
    // Additional constraint: no employee appears more than twice
    (forall emp :: emp > 0 ==> CountEmployee(events, emp) + CountEmployee(events, -emp) <= 2)
}

function CountEmployee(events: seq<int>, emp: int): nat
{
    if |events| == 0 then 0
    else (if events[0] == emp then 1 else 0) + CountEmployee(events[1..], emp)
}

predicate IsValidDayHelper(events: seq<int>, index: nat, inOffice: set<int>)
    decreases |events| - index
{
    if index >= |events| then
        inOffice == {}
    else
        var event := events[index];
        if event > 0 then
            event !in inOffice &&
            IsValidDayHelper(events, index + 1, inOffice + {event})
        else
            var employee := -event;
            employee > 0 && employee in inOffice &&
            IsValidDayHelper(events, index + 1, inOffice - {employee})
}

predicate IsValidPartition(events: seq<int>, partition: seq<nat>)
{
    |partition| > 0 &&
    Sum(partition) == |events| &&
    (forall i :: 0 <= i < |partition| ==> partition[i] > 0) &&
    IsPartitionValid(events, partition, 0)
}

predicate IsPartitionValid(events: seq<int>, partition: seq<nat>, startIdx: nat)
    decreases |partition|
{
    if |partition| == 0 then
        startIdx == |events|
    else
        var dayLength := partition[0];
        startIdx + dayLength <= |events| &&
        IsValidDay(events[startIdx..startIdx + dayLength]) &&
        IsPartitionValid(events, partition[1..], startIdx + dayLength)
}

method solve(input: string) returns (result: string)
    requires |input| > 0
    ensures result != ""
    ensures var lines := SplitLines(input);
            |lines| >= 2 ==>
            (var n := ParseInt(lines[0]);
             var events := ParseInts(lines[1]);
             n > 0 && |events| == n && 
             (forall i :: 0 <= i < |events| ==> events[i] != 0) ==>
             (result == "-1" || 
              (exists partition: seq<nat> :: 
                IsValidPartition(events, partition) &&
                result