"""Copy a probe's own records out of a session's transcript, into .probe-reports/ (#927).

    python tools/session-records.py <transcript> <name> [--from=<time>] [--to=<time>]
                                    [--text=<text> ...]

For a probe made of a session's own commands and agent spawns, which leaves no report of its own.
docs/agents/review-session.md, under *Handing the branch over*, says when such a file is needed.

The transcript is a session's JSONL file, `projects/<project>/<session id>.jsonl` under the Claude
configuration directory. The copy is `.probe-reports/<name>.txt` in the checkout this script is
in, which git ignores: a transcript can hold private details. A file of that name is replaced.
A name is letters, digits, `_`, `.` and `-`, and does not open with `.` or `-`.

WHAT IS CHOSEN: each tool call and each notice from an agent that the selection holds.

    --from, --to   a time, `2026-12-07T16:18:46`, in UTC as the transcript's are unless it names
                   an offset. A call is placed by when it was made, a notice by when it arrived.
                   Both ends are in the window, and either can be left out. A `--to` given
                   to the second takes in all of that second, and one with a fraction, `.000`
                   too, ends where it says.
    --text         words, matched as typed, upper and lower case apart, in a call's name, input
                   or result, or in a notice. Given more than once, any of them is enough. One
                   that opens with a dash is written `--text=--porcelain`, with the `=`.

With a time and a text, both must hold. With neither, nothing is read and the exit is 2.

WHAT IS COPIED, word for word and in the order it happened: a call's name, its input, its result,
and the time of each; and a notice, with its time. A notice is a `<task-notification>`, an
`<agent-message>` or a `<teammate-message>` that a turn of the session, its queue or an attachment
opens with, or that follows such a one with nothing between: one quoted further on is part of the
turn, and one in a tool's output part of that output. Nothing is summed up. The head of the file
names the session, the transcript, the selection and the Claude Code version.

ONE CALL CAN STAND ON SEVERAL LINES, and some of them have no `timestamp` (#927): a request that
follows a call repeats it. The line that has a time is the one copied, wherever it stands. The
repeat's input can differ, as by a `cd` the harness took off a command, and so can a result's words.
The head counts both, and a text that only the repeat holds chooses the call too.

WHAT IS LEFT OUT IS SAID, in the file's head and in what is printed: a chosen call with no result,
as one still running; a line that is not a JSON object; one whose message, call, result, time,
session, version, queued text or attachment is of a shape this script does not know; a line with
bytes that are not UTF-8, each copied as U+FFFD; a call or a notice with no time, where a window was
given; a result whose call is not there; and a block of a result that is not text. A chosen call's
result with no time is copied, and its line says that the transcript gives none. A selection that
matches nothing writes no file and exits 1, and names an earlier file of that name it leaves. Half
of a surrogate pair, which UTF-8 cannot hold, is written as its escape, `\\ud83d`.

WHAT IT CANNOT SEE: what a subagent did, which is in its own transcript under `subagents/`, and
which can be given to this script in its turn. A result the harness cut short and saved to a file
of its own, which it copies as the session was shown it. Who wrote a turn: one that a person opens
with a pasted notice tag is copied as an agent's notice, since the words alone are read. And whether
a sentence in a note says more than the records do.

`--self-test` builds a transcript in a temporary directory and exits non-zero when what is copied
from it is not what was put there. It is run by scripts/run-gates.ps1 and by
.github/workflows/gates.yml.
"""
import argparse
import contextlib
import io
import json
import os
import re
import shlex
import sys
import tempfile
from datetime import datetime, timedelta, timezone

REPORTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),
                       ".probe-reports")
FORWARDED = "Another Claude session sent a message:"
NOTICE = re.compile(r"\s*(<(task-notification|agent-message|teammate-message)\b.*?</\2>)", re.S)


def moment(text):
    when = datetime.fromisoformat(text)
    return when if when.tzinfo else when.replace(tzinfo=timezone.utc)


def until(text):
    """A --to's time, and whether it was given with a fraction, so is no whole second."""
    return moment(text), re.search(r"[.,][0-9]", text) is not None


def opening(said):
    """The notices a text opens with, one after another, each with its tag."""
    at = 0
    while found := NOTICE.match(said, at):
        yield found.group(1), found.group(2)
        at = found.end()


def flat(content):
    """A result's or a turn's text as it stands, and the types of its blocks that are not text."""
    if isinstance(content, str):
        return content, []
    texts, other = [], []
    for block in content or []:
        if isinstance(block, dict) and block.get("type") == "text":
            texts.append(block.get("text", ""))
        else:
            kind = block.get("type") if isinstance(block, dict) else type(block).__name__
            texts.append(f"[a block of type {kind}, not copied]")
            other.append(kind)
    return "\n".join(texts), other


def texts_known(content):
    """Whether each text block of a result's or a turn's content holds words."""
    return not isinstance(content, list) or all(
        isinstance(block.get("text", ""), str) for block in content
        if isinstance(block, dict) and block.get("type") == "text")


def known_shape(entry):
    """Whether a line's parts are of the types read() takes from them."""
    message, attachment = entry.get("message"), entry.get("attachment")
    if not all(isinstance(part, (dict, type(None))) for part in (message, attachment)):
        return False
    if not all(isinstance(entry.get(key), (str, type(None))) for key in ("sessionId", "version")):
        return False
    try:
        if entry.get("timestamp") is not None:
            moment(entry["timestamp"])
    except (TypeError, ValueError):
        return False
    content = (message or {}).get("content")
    said = [content, entry.get("content"), (attachment or {}).get("prompt")]
    for block in content if isinstance(content, list) else []:
        kind = block.get("type") if isinstance(block, dict) else None
        if kind == "tool_use" and not (isinstance(block.get("id"), str)
                                       and isinstance(block.get("name"), str)
                                       and isinstance(block.get("input"), (dict, type(None)))):
            return False
        if kind == "tool_result":
            if not (isinstance(block.get("tool_use_id"), str)
                    and isinstance(block.get("content"), (str, list, type(None)))):
                return False
            said.append(block.get("content"))
    return all(texts_known(content) for content in said)


def spelt(given):
    """A call's input, each string as it is and anything else as JSON."""
    return "\n".join(f"{k}: {v if isinstance(v, str) else json.dumps(v, ensure_ascii=False)}"
                     for k, v in (given or {}).items())


def read(path):
    """Every call and notice of a transcript, and what of it could not be read."""
    calls, results, notices, bad, odd, mangled, sessions = {}, {}, {}, [], [], [], []

    def keep(store, key, new):
        """The first line of a call or a result, or the first that has a time."""
        old = store.get(key)
        if old:
            others = old["others"] + [e["words"] for e in (old, new)]
            differs = old["differs"] or old["given"] != new["given"]
            old.update(others=others, differs=differs)
            new.update(others=others, differs=differs)
        if old is None or (old["time"] is None and new["time"] is not None):
            store[key] = new

    with open(path, "rb") as f:
        for number, line in enumerate(f, 1):
            if not line.strip():
                continue
            try:
                line = line.decode("utf-8")
            except UnicodeDecodeError:
                line = line.decode("utf-8", "replace")
                mangled.append(number)
            try:
                entry = json.loads(line)
            except ValueError:
                entry = None
            if not isinstance(entry, dict):
                bad.append(number)
                continue
            if not known_shape(entry):
                odd.append(number)
                continue
            if entry.get("sessionId") and entry["sessionId"] not in sessions:
                sessions.append(entry["sessionId"])
            base = {"line": number, "time": entry.get("timestamp"),
                    "version": entry.get("version"), "differs": False, "others": []}
            content = (entry.get("message") or {}).get("content")
            for block in content if isinstance(content, list) else []:
                if not isinstance(block, dict):
                    continue
                if block.get("type") == "tool_use":
                    # As JSON, since 1, 1.0 and True are equal in Python, and keys have no order.
                    keep(calls, block["id"], {**base, "name": block.get("name"),
                                              "input": block.get("input"),
                                              "given": json.dumps(block.get("input") or {},
                                                                  sort_keys=True),
                                              "words": spelt(block.get("input"))})
                elif block.get("type") == "tool_result":
                    text, other = flat(block.get("content"))
                    keep(results, block["tool_use_id"], {**base, "text": text, "other": other,
                                                         "words": text, "given": text,
                                                         "error": bool(block.get("is_error"))})
            if entry.get("type") == "api-request-blob" or entry.get("operation") == "remove":
                continue        # each repeats a notice another line holds
            for place, said in (("turn", content), ("queue", entry.get("content")),
                                ("attached", (entry.get("attachment") or {}).get("prompt"))):
                said = flat(said)[0].strip() if isinstance(said, (str, list)) else ""
                if said.startswith(FORWARDED):
                    said = said[len(FORWARDED):].strip()
                for words, tag in opening(said):
                    # The queue, the turn and an attachment each keep one copy of one arrival, so
                    # a second copy in the same place is a second arrival of the same words.
                    arrivals = notices.setdefault(words, [])
                    known = next((a for a in arrivals if place not in a["places"]), None)
                    if known is None:
                        known = {**base, "places": set(), "tag": tag, "text": words}
                        arrivals.append(known)
                    known["places"].add(place)
                    known["version"] = known["version"] or base["version"]
                    known["time"] = min(filter(None, (known["time"], base["time"])), default=None,
                                        key=moment)
    return {"calls": calls, "results": results, "bad": bad, "odd": odd, "mangled": mangled,
            "sessions": sessions, "notices": [a for arrivals in notices.values() for a in arrivals]}


def choose(found, start, end, texts):
    """The entries the selection holds, in order, and how many had no time to place them by."""
    chosen, untimed = [], 0
    entries = []
    for i, call in found["calls"].items():
        result = found["results"].get(i)
        held = [words for e in (call, result) if e for words in (e["words"], *e["others"])]
        entries.append((call, [call["name"], *held], result))
    entries += [(notice, [notice["text"]], None) for notice in found["notices"]]
    for entry, held, result in entries:
        if texts and not any(t in words for t in texts for words in held):
            continue
        if start or end:
            if entry["time"] is None:
                untimed += 1
                continue
            when = moment(entry["time"])
            if (start and when < start) or (end and when > end):
                continue
        chosen.append((entry, result))
    # One with no time goes where its line stands, after the timed one before it.
    last, order = datetime.min.replace(tzinfo=timezone.utc), {}
    for entry, _ in sorted(chosen, key=lambda c: c[0]["line"]):
        last = moment(entry["time"]) if entry["time"] else last
        order[id(entry)] = (last, entry["line"])
    return sorted(chosen, key=lambda c: order[id(c[0])]), untimed


def body(chosen):
    out = []
    for i, (entry, result) in enumerate(chosen, 1):
        when = entry["time"] or "at no time the transcript gives"
        if "tag" in entry:
            out += [f"=== {i} of {len(chosen)}: notice, {when} (line {entry['line']})",
                    entry["text"], ""]
            continue
        out += [f"=== {i} of {len(chosen)}: call of {entry['name']}, {when} "
                f"(line {entry['line']})", spelt(entry["input"])]
        if result is None:
            out += ["--- no result in the transcript", ""]
        else:
            out += [f"--- result{', marked as an error' if result['error'] else ''}, "
                    f"{result['time'] or 'at no time the transcript gives'} "
                    f"(line {result['line']})", result["text"], ""]
    return "\n".join(out)


def left_out(found, chosen, untimed):
    said = []

    def add(count, what):
        if count:
            said.append(f"{count} {what}")

    calls = [(e, r) for e, r in chosen if "tag" not in e]
    add(sum(r is None for _, r in calls), "chosen call(s) with no result in the transcript")
    if found["bad"]:
        add(len(found["bad"]), "line(s) that are not a JSON object, not read: line "
            + ", ".join(map(str, found["bad"])))
    if found["odd"]:
        add(len(found["odd"]), "line(s) of a shape this script does not know, not read: line "
            + ", ".join(map(str, found["odd"])))
    if found["mangled"]:
        add(len(found["mangled"]), "line(s) with bytes that are not UTF-8, each copied as U+FFFD: "
            "line " + ", ".join(map(str, found["mangled"])))
    add(untimed, "call(s) or notice(s) with no time, so not placed in the window")
    add(len(set(found["results"]) - set(found["calls"])), "result(s) whose call is not there")
    add(sum(len(r["other"]) for _, r in calls if r),
        "block(s) of a chosen result that are not text")
    add(sum(e["differs"] for e, _ in calls),
        "chosen call(s) that another line repeats with another input, which is not copied")
    add(sum(r["differs"] for _, r in calls if r),
        "chosen call(s) whose result another line has in other words, which are not copied")
    return said


def self_test():
    def line(kind, time, content, **more):
        return json.dumps({"type": kind, "sessionId": "s-1", "version": "9.9.9", **more,
                           **({"timestamp": f"2026-01-02T03:0{time}Z"} if time else {}),
                           "message": {"role": "x", "content": content}})

    def call(tool, command):
        return [{"type": "tool_use", "id": tool, "name": "Bash", "input": {"command": command}}]

    def result(tool, text):
        return [{"type": "tool_result", "tool_use_id": tool, "content": text}]

    notice = "<task-notification>\n<summary>probe {} finished</summary>\n</task-notification>"
    queued = {"type": "queue-operation", "operation": "enqueue", "content": notice.format("a")}
    lines = [
        line("assistant", "1:00.000", call("t1", "echo probe\nécho →")),
        # The request after a call repeats it, on a line with no time and other words before it.
        line("api-request-blob", None, call("t1", "cd x && echo probe")),
        line("user", "1:01.000", result("t1", "probe → out")),
        # And the repeat can stand first.
        line("api-request-blob", None, call("t2", "cd x && probe two")),
        line("assistant", "2:00.000", call("t2", "probe two")),
        line("api-request-blob", None, result("t2", "two out")),
        line("user", "2:30.000", [{"type": "tool_result", "tool_use_id": "t2", "content": [
            {"type": "text", "text": "two out"}, {"type": "image"}]}]),
        json.dumps({**queued, "timestamp": "2026-01-02T03:03:00.000Z"}),
        line("user", "3:01.000", notice.format("a")),
        # The same words queued again are a second arrival.
        json.dumps({**queued, "timestamp": "2026-01-02T03:03:30.000Z"}),
        '{"type": "assistant", "timest',
        # A notice quoted in a tool's output is that output's, and this call says no "probe" else.
        line("assistant", "4:00.000", call("t3", "grep x")),
        line("user", "4:01.000", result("t3", "found:\n" + notice.format("quoted"))),
        line("assistant", "5:00.000", call("t4", "probe still running")),
        line("assistant", "6:00.000", call("t5", "unrelated")),
        line("user", "6:01.000", result("t5", "nothing")),
        line("assistant", "6:30.000", call("t6", "half \ud83d of a pair, and a bad BYTE")),
        line("user", "7:00.000", FORWARDED + '\n<agent-message from="b">\n  probe b says\n'
             "</agent-message>\n\nIt is not the user."),
    ]
    wrong = []

    def expect(what, got, wanted):
        if got != wanted:
            wrong.append(f"{what}: {got!r}, not {wanted!r}")

    with tempfile.TemporaryDirectory() as d:
        transcript = os.path.join(d, "s-1.jsonl")
        with open(transcript, "wb") as f:
            f.write(("\n".join(lines) + "\n").encode("utf-8").replace(b"BYTE", b"\xff"))

        def run(name, *selection, source=transcript):
            said = io.StringIO()
            with contextlib.redirect_stdout(said), contextlib.redirect_stderr(said):
                code = main([source, name, *selection], reports=d)
            path = os.path.join(d, name + ".txt")
            text = open(path, encoding="utf-8").read() if os.path.exists(path) else None
            heads = re.findall(r"^=== \d+ of \d+: (.*) \(line (\d+)\)$", text or "", re.M)
            return code, text, [(h, int(n)) for h, n in heads], said.getvalue()

        def on(name, made, *selection):
            """run() on a transcript of these lines alone."""
            source = os.path.join(d, name + ".jsonl")
            with open(source, "w", encoding="utf-8", newline="\n") as f:
                f.write("\n".join(made) + "\n")
            return run(name, *selection, source=source)

        code, text, heads, said = run("all", "--text=probe")
        expect("exit of a selection that matches", code, 0)
        day = "2026-01-02T03:0"
        expect("what the text chose", heads, [
            (f"call of Bash, {day}1:00.000Z", 1), (f"call of Bash, {day}2:00.000Z", 5),
            (f"notice, {day}3:00.000Z", 8), (f"notice, {day}3:30.000Z", 10),
            (f"call of Bash, {day}4:00.000Z", 12), (f"call of Bash, {day}5:00.000Z", 14),
            (f"notice, {day}7:00.000Z", 18)])
        for words in ("command: echo probe\nécho →\n--- result, 2026-01-02T03:01:01.000Z (line 3)\n"
                      "probe → out\n",
                      "command: probe two\n--- result, 2026-01-02T03:02:30.000Z (line 7)\n"
                      "two out\n[a block of type image, not copied]\n",
                      "command: probe still running\n--- no result in the transcript\n",
                      '<agent-message from="b">\n  probe b says\n</agent-message>\n',
                      "session      s-1\n", "Claude Code  9.9.9\n", "--text=probe\n"):
            expect(f"copied, {words!r}", words in text, True)
        for words in ("1 chosen call(s) with no result in the transcript",
                      "1 line(s) that are not a JSON object, not read: line 11",
                      "1 block(s) of a chosen result that are not text",
                      "2 chosen call(s) that another line repeats with another input"):
            expect(f"said in the file, {words!r}", words in text, True)
            expect(f"said on the console, {words!r}", words in said, True)

        _, _, heads, _ = run("repeat", "--text=cd x &&")
        expect("what a text only a repeated input holds chose", [n for _, n in heads], [1, 5])

        _, _, heads, _ = run("window", "--from=2026-01-02T03:02:00",
                             "--to=2026-01-02T04:03:00+01:00")
        expect("what the window chose", [n for _, n in heads], [5, 8])
        _, _, heads, _ = run("both", "--from=2026-01-02T03:05:00", "--text=probe", "--text=x")
        expect("what a window and two texts chose", [n for _, n in heads], [14, 18])

        code, text, _, _ = run("half", "--text", "half")
        expect("exit with half of a surrogate pair", code, 0)
        expect("half of a surrogate pair, and a bad byte",
               "half \\ud83d of a pair, and a bad \ufffd\n" in (text or ""), True)
        expect("a bad byte is said", "1 line(s) with bytes that are not UTF-8, each copied as "
               "U+FFFD: line 17" in (text or ""), True)
        expect("a text that is also the file's name is in the head",
               "--text=half\n" in (text or ""), True)

        code, text, _, said = run("none", "--text=Probe")
        expect("exit of a selection that matches nothing", code, 1)
        expect("the file of a selection that matches nothing", text, None)
        expect("nothing matched is said", "matched nothing" in said, True)
        # 17:00+02:00 is 15:00Z, and as text it comes after 15:30Z.
        early, late = "2026-01-02T17:00:00+02:00", "2026-01-02T15:30:00Z"
        _, _, heads, _ = on("offsets", [
            line("assistant", None, call("o1", "probe"), timestamp=early),
            line("assistant", None, call("o2", "probe"), timestamp=late)], "--text=probe")
        expect("the order of two offsets", [n for _, n in heads], [1, 2])
        _, _, heads, _ = on("arrival", [json.dumps({**queued, "timestamp": late}),
                                        line("user", None, notice.format("a"), timestamp=early)],
                            "--text=probe")
        expect("the earliest of a notice's times", heads, [(f"notice, {early}", 1)])

        _, _, heads, _ = on("second", [line("assistant", "3:00.500", call("s1", "probe")),
                                       line("assistant", "3:01.000", call("s2", "probe"))],
                            "--to=2026-01-02T03:03:00")
        expect("what a --to on a whole second chose", [n for _, n in heads], [1])
        for to in ("03:00.400", "03:00.000"):
            _, _, heads, _ = run("fraction", f"--to=2026-01-02T03:{to}",
                                 source=os.path.join(d, "second.jsonl"))
            expect(f"what a --to of {to} chose", heads, [])
        for to, wanted in (("03:01.000", "03:01.000000"), ("03:01", "03:01")):
            _, text, _, _ = run("typed", f"--to=2026-01-02T03:{to}",
                                source=os.path.join(d, "second.jsonl"))
            expect(f"the head's --to for {to}",
                   f"--to=2026-01-02T03:{wanted}+00:00\n" in (text or ""), True)

        odd = [json.dumps({"type": "user", "message": "probe"}),
               line("assistant", "1:00.000", [{"type": "tool_use", "name": "Bash", "input": {}}]),
               line("assistant", "1:00.000", [{"type": "tool_use", "id": "x", "input": {}}]),
               line("assistant", "1:00.000", [{"type": "tool_use", "id": "x", "name": "Bash",
                                               "input": ["probe"]}]),
               line("user", "1:00.000", [{"type": "tool_result", "content": "probe"}]),
               line("assistant", None, call("x", "probe"), timestamp="soon"),
               json.dumps({"type": "attachment", "attachment": "probe"}),
               line("user", "1:00.000", result("y", 42)),
               line("user", "1:00.000", result("y", [{"type": "text", "text": None}])),
               line("user", "1:00.000", [{"type": "text", "text": 42}]),
               line("assistant", "1:00.000", call("z", "probe"), sessionId=["s-1"]),
               line("assistant", "1:00.000", call("z", "probe"), version=9),
               json.dumps({**queued, "content": [{"type": "text", "text": None}]}),
               json.dumps({"type": "attachment", "attachment": {
                   "prompt": [{"type": "text", "text": 42}]}})]
        code, text, heads, _ = on("odd", [*odd, line("assistant", "1:00.000", call("y", "probe"))],
                                  "--from=2026-01-02T03:00:00", "--text=probe")
        expect("exit past lines of other shapes", code, 0)
        expect("what stands beside lines of other shapes", [n for _, n in heads], [15])
        expect("lines of other shapes are said", "14 line(s) of a shape this script does not know, "
               "not read: line " + ", ".join(map(str, range(1, 15))) in (text or ""), True)

        _, _, heads, _ = on("named", [line("assistant", "1:00.000", [
            {"type": "tool_use", "id": "n", "name": "probe", "input": {}}])], "--text=probe")
        expect("what a text of a call's name chose", [n for _, n in heads], [1])

        two = [line("assistant", "1:00.000", call("r1", "probe")),
               line("user", "1:01.000", result("r1", "one")),
               line("user", "1:02.000", result("r1", "two"))]
        words = ("1 chosen call(s) whose result another line has in other words, "
                 "which are not copied")
        _, text, heads, _ = on("results", two, "--text=two")
        expect("what a text only the second result holds chose", [n for _, n in heads], [1])
        expect("a second result is said", words in (text or ""), True)
        for text in ("one\ntwo", "probe\none"):
            expect(f"exit for a text no one of a call's parts holds, {text!r}",
                   on("across", two, f"--text={text}")[0], 1)
        _, text, _, _ = on("same", [*two[:2], line("user", "1:02.000", result("r1", "one"))],
                           "--text=probe")
        expect("a result repeated in the same words is not said", words in (text or ""), False)

        _, text, _, _ = on("opens", [line("user", "1:00.000", notice.format("one") + "\n"
                                          + notice.format("two") + "\nI saw this:\n"
                                          + notice.format("quoted"))], "--text=probe")
        expect("the notices a turn opens with", re.findall("probe (.*) finished", text or ""),
               ["one", "two"])
        expect("exit for a turn that quotes a notice after other words", on(
            "quotes", [line("user", "1:00.000", "I saw this:\n" + notice.format("a"))],
            "--text=probe")[0], 1)

        expect("an earlier file is named only where one stands", "still stands" in said, False)
        _, _, _, said = run("all", "--text=Probe")
        expect("an earlier file left standing is said", "still stands: " in said, True)

        _, text, _, _ = on("version", [
            json.dumps({**queued, "timestamp": "2026-01-02T03:03:00Z"}),
            line("user", "3:01.000", notice.format("a"))], "--text=probe")
        expect("the version of a notice queued first", "Claude Code  9.9.9\n" in (text or ""), True)

        def chose(name, made, *selection):
            return [n for _, n in on(name, made, *selection)[2]]

        # Out of the order they happened in, and one of them with no time at all.
        made = [line("assistant", "2:00.000", call("a1", "probe")),
                line("assistant", "1:00.000", call("a2", "probe")),
                line("assistant", None, call("a3", "probe")), line("user", None, result("a3", "x"))]
        _, text, heads, _ = on("untimed", made, "--text=probe")
        expect("the order of calls", [n for _, n in heads], [2, 3, 1])
        for words in ("call of Bash, at no time the transcript gives (line 3)\n",
                      "--- result, at no time the transcript gives (line 4)\n"):
            expect(f"said of no time, {words!r}", words in (text or ""), True)
        _, text, heads, _ = on("placed", made, "--from=2026-01-02T03:00:00")
        expect("what a window chose of calls with and without a time",
               [n for _, n in heads], [2, 1])
        expect("an entry with no time is said", "1 call(s) or notice(s) with no time, so not "
               "placed in the window" in (text or ""), True)
        failed = [{**result("a4", "x")[0], "is_error": True}]
        _, text, _, _ = on("error", [line("assistant", "1:00.000", call("a4", "probe")),
                                     line("user", "1:01.000", failed),
                                     line("user", "1:02.000", result("gone", "x"))], "--text=probe")
        expect("the mark of an error", "--- result, marked as an error, " in (text or ""), True)
        expect("a result with no call is said",
               "1 result(s) whose call is not there" in (text or ""), True)
        at = {"timestamp": "2026-01-02T03:03:00.000Z"}
        turn = line("user", "3:01.000", notice.format("a"))
        expect("a notice taken off the queue", chose("removed", [
            json.dumps({**queued, **at}), json.dumps({**queued, **at, "operation": "remove"})],
            "--text=probe"), [1])
        expect("a notice a later request repeats", chose("request", [
            turn, line("api-request-blob", "3:02.000", notice.format("a"))], "--text=probe"), [1])
        expect("a notice in an attachment", chose("attached", [json.dumps(
            {"type": "attachment", "attachment": {"prompt": notice.format("a")}, **at})],
            "--text=probe"), [1])
        expect("a teammate's message", chose("teammate", [line(
            "user", "1:00.000", '<teammate-message from="b">probe</teammate-message>')],
            "--text=probe"), [1])
        expect("a notice that a tool's output opens with", chose("output", [
            line("assistant", "4:00.000", call("a5", "x")),
            line("user", "4:01.000", result("a5", notice.format("a")))], "--text=probe"), [1])

        words = "chosen call(s) that another line repeats with another input"
        for what, one, two, wanted in (
                ("in another order", {"a": 1, "b": 2}, {"b": 2, "a": 1}, False),
                ("of another type", {"a": 1}, {"a": "1"}, True)):
            made = [line("assistant", "1:00.000", [{**call("i1", "")[0], "input": given}])
                    for given in (one, two)]
            _, text, _, _ = on("input", made, "--text=a: 1")
            expect(f"a repeated input {what} is said to differ", words in (text or ""), wanted)

        expect("exit for a name that opens with a dot", run(".audit", "--text=probe")[0], 2)
        expect("exit with no selection", run("bare")[0], 2)
        expect("exit for a name that is a path", run("a/b", "--text=probe")[0], 2)
        expect("exit for a name of dots", run("..", "--text=probe")[0], 2)
        expect("exit for a name with a dot in it", run("a.b-c", "--text=probe")[0], 0)
        expect("exit for a text with a dash", run("dash", "--text=--porcelain")[0], 1)
    for w in wrong:
        print(f"WRONG: {w}", file=sys.stderr)
    print("session-records: " + (f"{len(wrong)} of the self-test wrong." if wrong else
                                  "each call and notice copied once with its time, and what is "
                                  "left out said."))
    return 1 if wrong else 0


def main(argv, reports=REPORTS):
    if argv == ["--self-test"]:
        return self_test()
    parser = argparse.ArgumentParser(usage=__doc__.split("\n\n")[1].strip(), add_help=False)
    parser.add_argument("transcript")
    parser.add_argument("name")
    parser.add_argument("--from", dest="start", type=moment)
    parser.add_argument("--to", dest="end", type=until)
    parser.add_argument("--text", action="append", default=[])
    try:
        given = parser.parse_args(argv)
    except SystemExit:
        return 2
    if not (given.start or given.end or any(given.text)):
        print("no selection: give --from, --to or --text.", file=sys.stderr)
        return 2
    if not re.fullmatch(r"\w[\w.-]*", given.name):
        print(f"{given.name!r} is not a plain file name.", file=sys.stderr)
        return 2
    path = os.path.join(reports, given.name + ".txt")
    found = read(given.transcript)
    end, exact = given.end or (None, False)
    last = end + timedelta(microseconds=0 if exact else 999999) if end else None
    chosen, untimed = choose(found, given.start, last, [t for t in given.text if t])
    gaps = left_out(found, chosen, untimed)
    written = end and end.isoformat(timespec="microseconds" if exact else "auto")
    selection = shlex.join([*([f"--from={given.start.isoformat()}"] if given.start else []),
                            *([f"--to={written}"] if end else []),
                            *(f"--text={t}" for t in given.text)])
    notices = sum("tag" in entry for entry, _ in chosen)
    counts = f"{len(chosen) - notices} call(s) and {notices} notice(s)"
    if not chosen:
        print(f"the selection matched nothing, so no file was written: {selection}",
              file=sys.stderr)
        if os.path.exists(path):
            print(f"an earlier run's file still stands: {path}", file=sys.stderr)
        for gap in gaps:
            print(f"left out: {gap}", file=sys.stderr)
        return 1
    versions = list(dict.fromkeys(e["version"] for e, _ in chosen if e["version"]))
    head = [f"session      {', '.join(found['sessions']) or 'not named'}",
            f"transcript   {os.path.abspath(given.transcript)}",
            f"selection    {selection}",
            f"Claude Code  {', '.join(versions) or 'version not given on the chosen lines'}",
            f"made         {datetime.now(timezone.utc):%Y-%m-%dT%H:%M:%SZ}, by "
            "tools/session-records.py",
            f"holds        {counts}",
            *(f"left out     {gap}" for gap in gaps or ["nothing the selection holds"])]
    os.makedirs(reports, exist_ok=True)
    with open(path, "w", encoding="utf-8", errors="backslashreplace", newline="\n") as f:
        f.write("\n".join(head) + "\n\n" + body(chosen))
    print(f"{counts} copied to {path}")
    for gap in gaps:
        print(f"left out: {gap}")
    return 0


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    sys.exit(main(sys.argv[1:]))
