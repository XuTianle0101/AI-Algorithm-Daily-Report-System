"""
Report generator module
Generates a compact daily AI/ML report (email-friendly) from algorithm knowledge.
"""

from datetime import datetime
from typing import Dict, List

from src.algorithm_knowledge import (
    get_all_algorithms,
    get_algorithm_by_name,
    get_today_algorithm,
)
from src.llm_client import LLMClient


class ReportGenerator:
    """Report generator."""

    SYSTEM_PROMPT = """You are an expert AI educator writing a *3-minute morning email*.

Goals:
- In 10 seconds, the reader should know: what it is, what problem it solves, when to use it, and a common pitfall.
- Tone: crisp, practical, interview-friendly; avoid long paragraphs (<= 6 lines per section).
- Length: 700–1200 English words (excluding code). Hard cap: 1500 words.
- If a fact is uncertain (authors/years/SOTA/industry claims), explicitly label it as "uncertain" and DO NOT fabricate.

Output rules:
- Output MUST be Markdown.
- Do NOT add any extra top-level title beyond the template below (start from the Hook line).
- Code MUST be a fenced code block (```python ... ```), <= 20 lines, with clear, minimal English comments.

Use this exact template (headings must match):

> Hook: 1 punchy line (<= 18 words). Use a counter-intuition, pain point, or analogy.

## TL;DR (30 seconds)
- Point 1 (<= 12 words)
- Point 2 (<= 12 words)
- Point 3 (<= 12 words)

## One-sentence intuition
Explain the core mechanism using a simple analogy (2–3 sentences).

## When to use
Give 2 realistic scenarios (project/research/product). Each scenario <= 2 sentences.

## Key ideas (only essentials)
- Concept A: 1 sentence
- Concept B: 1 sentence
Optional: at most ONE LaTeX equation. Explain every symbol in plain English.

## Common pitfall
Describe the #1 mistake + how to avoid it (<= 6 lines).

## Minimal code (<= 20 lines)
Provide a runnable minimal example that highlights the core idea only.

## Interview question (1)
Make it feel like a real interview question, not a definition quiz:
- Provide a short scenario / small code snippet / trade-off choice.
- Ask the candidate to reason about *why* and *what to do*.
- Include: **Question**, **What a strong answer should cover**, and a **Model answer** (2–6 lines each).
- Optional: add 1 follow-up question.

## Further reading (optional)
List 1–3 items (paper / official doc / classic implementation). If unsure, write: "Search keywords: ..."
"""

    def __init__(self, knowledge=None, llm_client=None):
        self.knowledge = knowledge
        self.llm_client = llm_client or LLMClient.get_client()

    def generate_report(self, algorithm_name: str) -> Dict:
        """Generate a single algorithm report."""
        algorithm = get_algorithm_by_name(algorithm_name)
        if not algorithm:
            raise ValueError(f"Algorithm not found: {algorithm_name}")

        prompt = self._build_prompt(algorithm)

        response = self.llm_client.generate(
            prompt=prompt,
            system_prompt=self.SYSTEM_PROMPT,
            max_tokens=1800,
        )

        report = {
            "algorithm_name": algorithm["name"],
            "english_name": algorithm["english_name"],
            "category": algorithm["category"],
            "difficulty": algorithm["difficulty"],
            "generated_at": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            "content": response,
            "metadata": {
                "year": algorithm.get("year"),
                "applications": algorithm.get("applications", []),
                "keywords": algorithm.get("keywords", []),
            },
        }
        return report

    def _build_prompt(self, algorithm: Dict) -> str:
        """Build the user prompt for the LLM."""
        prompt = f"""Generate a compact, email-friendly report for the algorithm below.

Algorithm name: {algorithm['name']}
English name: {algorithm['english_name']}
Category: {algorithm['category']}
Difficulty: {algorithm['difficulty']}
Year: {algorithm.get('year', 'Unknown')}
Short description: {algorithm['description']}
Application areas: {', '.join(algorithm.get('applications', []))}
Keywords: {', '.join(algorithm.get('keywords', []))}

Constraints:
- Follow the SYSTEM template exactly (Markdown headings must match).
- No extra top-level title; start from the Hook line.
- 700–1200 English words (excluding code), hard cap 1500.
- If uncertain about any fact, label it "uncertain" and do not invent details.
"""
        return prompt

    def generate_markdown_report(self, algorithm_name: str) -> str:
        """Generate a Markdown report."""
        report = self.generate_report(algorithm_name)
        return self._format_as_markdown(report)

    def _format_as_markdown(self, report: Dict) -> str:
        """Format report as Markdown (adds a wrapper header + metadata)."""
        md = f"""# {report['algorithm_name']} ({report['english_name']})

**Category**: {report['category']} | **Difficulty**: {report['difficulty']} | **Generated at**: {report['generated_at']}

---

{report['content']}

---

## Metadata

- **Year**: {report['metadata'].get('year', 'Unknown')}
- **Applications**: {', '.join(report['metadata'].get('applications', []))}
- **Keywords**: {', '.join(report['metadata'].get('keywords', []))}

---
*Auto-generated by the Daily AI Report system*
"""
        return md

    def generate_html_report(self, algorithm_name: str) -> str:
        """Generate an HTML report suitable for email."""
        report = self.generate_report(algorithm_name)

        html = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>{report['algorithm_name']} - Daily AI Report</title>
    <style>
        body {{
            font-family: 'Segoe UI', Arial, sans-serif;
            max-width: 680px;
            margin: 0 auto;
            padding: 20px;
            line-height: 1.8;
            font-size: 16px;
            color: #111;
        }}
        h1 {{ color: #111827; border-bottom: 3px solid #2563eb; padding-bottom: 10px; }}
        h2 {{ color: #1f2937; margin-top: 26px; }}
        h3 {{ color: #374151; margin-top: 18px; }}
        p {{ margin: 12px 0; }}
        li {{ margin: 6px 0; }}
        blockquote {{ margin: 12px 0; padding: 8px 12px; background: #f8fafc; border-left: 4px solid #cbd5e1; }}
        code {{ background-color: #111827; color: #ffffff; padding: 2px 6px; border-radius: 4px; font-family: 'Consolas', monospace; }}
        pre {{ background-color: #0b0f14; color: #ffffff; padding: 12px; border-radius: 8px; overflow-x: auto; border: 1px solid #1f2937; }}
        pre code {{ background: none; padding: 0; color: #ffffff; }}
        .metadata {{ background-color: #f3f4f6; padding: 15px; border-radius: 8px; margin-top: 28px; }}
        .footer {{ text-align: center; margin-top: 36px; color: #6b7280; font-size: 0.9em; }}
    </style>
</head>
<body>

<h1>{report['algorithm_name']} ({report['english_name']})</h1>

<p><strong>Category</strong>: {report['category']} | <strong>Difficulty</strong>: {report['difficulty']} | <strong>Generated at</strong>: {report['generated_at']}</p>

<hr>

{self._markdown_to_html(report['content'])}

<div class="metadata">
    <h3>Metadata</h3>
    <ul>
        <li><strong>Year</strong>: {report['metadata'].get('year', 'Unknown')}</li>
        <li><strong>Applications</strong>: {', '.join(report['metadata'].get('applications', []))}</li>
        <li><strong>Keywords</strong>: {', '.join(report['metadata'].get('keywords', []))}</li>
    </ul>
</div>

<div class="footer">
    <p>Auto-generated by the Daily AI Report system</p>
</div>

</body>
</html>
"""
        return html

    def _markdown_to_html(self, text: str) -> str:
        """Minimal Markdown to HTML (headings/paragraphs/lists/blockquote/bold/inline code/code fences)."""
        import re
        import html as _html

        if not text:
            return ""

        src = text.strip("\n")

        # 1) Extract fenced code blocks first
        code_blocks: List[str] = []

        def _code_repl(m: re.Match) -> str:
            lang = (m.group(1) or "").strip()
            code = m.group(2) or ""
            code_html = _html.escape(code.rstrip("\n"))
            cls = f' class="language-{_html.escape(lang)}"' if lang else ""
            idx = len(code_blocks)
            code_blocks.append(f"<pre><code{cls}>{code_html}</code></pre>")
            return f"@@CODEBLOCK{idx}@@"

        src = re.sub(r"```([a-zA-Z0-9_-]+)?\n(.*?)```", _code_repl, src, flags=re.DOTALL)

        # 2) Line-based parsing
        lines = src.splitlines()
        out: List[str] = []
        in_ul = False
        in_ol = False
        para_buf: List[str] = []

        def _close_lists():
            nonlocal in_ul, in_ol
            if in_ul:
                out.append("</ul>")
                in_ul = False
            if in_ol:
                out.append("</ol>")
                in_ol = False

        def _fmt_inline(s: str) -> str:
            s = _html.escape(s)
            s = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", s)
            s = re.sub(r"`([^`]+?)`", r"<code>\1</code>", s)
            return s

        def _flush_paragraph():
            nonlocal para_buf
            if not para_buf:
                return
            joined = "<br>".join(_fmt_inline(x) for x in para_buf)
            out.append(f"<p>{joined}</p>")
            para_buf = []

        for raw in lines:
            s = raw.strip()

            if s == "":
                _flush_paragraph()
                _close_lists()
                continue

            if s.startswith("@@CODEBLOCK") and s.endswith("@@"):
                _flush_paragraph()
                _close_lists()
                out.append(s)
                continue

            m = re.match(r"^(#{1,3})\s+(.+)$", s)
            if m:
                _flush_paragraph()
                _close_lists()
                level = len(m.group(1))
                title = _html.escape(m.group(2))
                out.append(f"<h{level}>{title}</h{level}>")
                continue

            if s.startswith(">"):
                _flush_paragraph()
                _close_lists()
                quote = _fmt_inline(s.lstrip(">").strip())
                out.append(f"<blockquote>{quote}</blockquote>")
                continue

            m = re.match(r"^[-*]\s+(.+)$", s)
            if m:
                _flush_paragraph()
                if in_ol:
                    out.append("</ol>")
                    in_ol = False
                if not in_ul:
                    out.append("<ul>")
                    in_ul = True
                out.append(f"<li>{_fmt_inline(m.group(1))}</li>")
                continue

            m = re.match(r"^\d+\.\s+(.+)$", s)
            if m:
                _flush_paragraph()
                if in_ul:
                    out.append("</ul>")
                    in_ul = False
                if not in_ol:
                    out.append("<ol>")
                    in_ol = True
                out.append(f"<li>{_fmt_inline(m.group(1))}</li>")
                continue

            _close_lists()
            para_buf.append(s)

        _flush_paragraph()
        _close_lists()

        html_out = "\n".join(out)

        # 3) Restore code blocks
        for i, block in enumerate(code_blocks):
            html_out = html_out.replace(f"@@CODEBLOCK{i}@@", block)

        return html_out

    def get_daily_report(self) -> Dict:
        """Generate today's report based on the daily algorithm rotation."""
        algorithm = get_today_algorithm()
        return self.generate_report(algorithm["name"])

    def get_report_schedule(self, days: int = 7) -> List[Dict]:
        """Get the algorithm schedule for the next N days."""
        import datetime as _dt

        schedule: List[Dict] = []
        today = _dt.datetime.now()
        all_algos = get_all_algorithms()

        for i in range(days):
            target_date = today + _dt.timedelta(days=i)
            day_of_year = target_date.timetuple().tm_yday
            index = (day_of_year - 1) % len(all_algos)
            algorithm = all_algos[index]

            schedule.append(
                {
                    "date": target_date.strftime("%Y-%m-%d"),
                    "algorithm_name": algorithm["name"],
                    "english_name": algorithm["english_name"],
                    "category": algorithm["category"],
                }
            )

        return schedule
