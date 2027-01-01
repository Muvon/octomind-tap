"""Checks for the activation "rules:" of a skill.

Octomind compiles match() and grep() patterns with Rust's "regex" crate. A pattern it
cannot compile never matches, and Octomind prints no warning, so it has to fail here.
"""

from __future__ import annotations

import re

RULES_BLOCK = re.compile(r"^rules:\n((?:[ \t]+- .*\n?)+)", re.MULTILINE)
KNOWN_CHECKS = {"file", "content", "grep", "env", "match", "bin", "session", "workdir", "semantic"}
MESSAGE_CHECKS = {"content", "match", "semantic"}

# An escape or a whole character class: brackets and commas inside it are plain text.
LITERAL = r"\\[pPxuU]\{\w+\}|\\.|\[\^?\]?(?:\\.|[^\]\\])*\]"
TOKEN = re.compile(LITERAL + r"|[(){},]")
CASE_FLAG = re.compile(r"\(\?[a-zA-Z-]*i[a-zA-Z-]*[:)]")

# Python compiles these, Rust does not.
UNSUPPORTED_GROUP = re.compile(r"\(\?(?:<?[=!]|>|\(|#|P=)")
UNSUPPORTED_ESCAPE = re.compile(r"\\[0-9Z]")
UNSUPPORTED_BRACE = re.compile(r"\{(?!\d+(?:,\d*)?\})")
# Rust compiles these, Python does not, so a Python error proves nothing.
RUST_ONLY = re.compile(r"\\[pPz]|\\[xuU]\{|\[\[:|\(\?<\w|\(\?[a-zA-Z]*-[a-zA-Z]+\)|(?<=.)\(\?[a-zA-Z]+\)", re.DOTALL)


def split_checks(rule: str) -> tuple[list[tuple[str, str]], str]:
    """The (type, argument) checks of one rule line, and the text after the last readable one."""
    checks, rest = [], rule.strip()
    while rest and not rest.startswith("#"):
        depth = 0
        for token in TOKEN.finditer(rest):
            depth += {"(": 1, ")": -1}.get(token[0], 0)
            if token[0] == ")" and depth == 0:
                break
        else:
            return checks, rest
        kind, _, argument = rest[: token.start()].partition("(")
        checks.append((kind.strip(), argument.strip()))
        rest = rest[token.end() :].lstrip()
    return checks, ""


def grep_pattern(argument: str) -> str:
    """The pattern of grep(pattern, glob): everything before the last comma outside brackets."""
    depth, end = 0, len(argument)
    for token in TOKEN.finditer(argument):
        depth += {"(": 1, "{": 1, ")": -1, "}": -1}.get(token[0], 0)
        if token[0] == "," and depth == 0:
            end = token.start()
    return argument[:end]


def pattern_error(pattern: str) -> str | None:
    """Why Rust's regex crate rejects the pattern, or None."""
    structure = re.sub(LITERAL, "x", pattern)
    if UNSUPPORTED_GROUP.search(structure):
        return "look-ahead, look-behind, atomic, conditional and comment groups are not supported"
    if any(UNSUPPORTED_ESCAPE.match(escape) for escape in re.findall(r"\\.", pattern)):
        return r"backreferences and \Z are not supported"
    if UNSUPPORTED_BRACE.search(structure):
        return r"write a literal { as \{"
    # Rust reads [ inside a class as a nested class; a ] right after the opening bracket is a literal.
    brackets = re.sub(r"\[\^?\]", "[", re.sub(r"\\.", "x", pattern))
    if brackets.count("[") > brackets.count("]"):
        return r"unclosed [; write a literal [ as \["
    try:
        re.compile(pattern)
    except re.error as error:
        if not RUST_ONLY.search(pattern):
            return str(error)
    return None


def lint_rules(frontmatter: str) -> list[str]:
    """One message for every problem in the rules of a skill's frontmatter."""
    errors = []
    block = RULES_BLOCK.search(frontmatter + "\n")
    for line in block[1].splitlines() if block else []:
        rule = line.strip()[2:].strip()
        checks, unread = split_checks(rule)
        if unread or not all(argument for _, argument in checks):
            errors.append(f"RULE_UNPARSED: rule '{rule}' has text outside type(argument), an unclosed bracket or an empty argument")
            continue
        types = {kind for kind, _ in checks}
        unknown = sorted(types - KNOWN_CHECKS)
        if unknown:
            errors.append(f"RULE_UNKNOWN_CHECK: rule '{rule}' uses {', '.join(unknown)}(); octomind ignores unknown checks, so it never fires")
        elif types != {"session"} and not MESSAGE_CHECKS & types:
            errors.append(
                f"RULE_NO_INTENT: rule '{rule}' checks only the workspace, so it loads the skill for any request; "
                "add content(), match() or semantic() on the same line"
            )
        for kind, argument in checks:
            if kind not in ("match", "grep"):
                continue
            problem = pattern_error(grep_pattern(argument) if kind == "grep" else argument)
            if problem:
                errors.append(f"RULE_BAD_PATTERN: {kind}({argument}) never fires, because octomind cannot compile it: {problem}")
            elif kind == "match" and not CASE_FLAG.search(argument) and re.sub(r"\\.", "", argument).upper() != re.sub(r"\\.", "", argument):
                errors.append(
                    f"RULE_CASE: match({argument}) misses capital letters, such as the first word of a sentence; "
                    "start it with (?i), and put a part whose case matters in (?-i:...)"
                )
    return errors
