from registry import TOOLS
from sumy.parsers.plaintext import PlaintextParser
from sumy.nlp.tokenizers import Tokenizer
from sumy.summarizers.lsa import LsaSummarizer

def split_text(state):
    text = state.get("text", "")
    size = state.get("chunk_size", 200)
    chunks = [text[i:i+size] for i in range(0, len(text), size)]
    state["chunks"] = chunks
    state.setdefault("log", []).append(f"split_text → {len(chunks)} chunks")

def generate_summaries(state):
    chunks = state.get("chunks", [])
    summaries = []
    for chunk in chunks:
        parser = PlaintextParser.from_string(chunk, Tokenizer("english"))
        summarizer = LsaSummarizer()
        result = summarizer(parser.document, 1)
        summaries.append(" ".join(str(s) for s in result))
    state["summaries"] = summaries
    state.setdefault("log", []).append("generate_summaries (SUMY)")

def merge_summaries(state):
    state["summary"] = " ".join(state.get("summaries", []))
    state.setdefault("log", []).append("merge_summaries")

def refine_summary(state):
    refined = " ".join(state["summary"].split())
    state["summary"] = refined
    state.setdefault("log", []).append("refine_summary")

def length_check(state):
    max_len = state.get("max_length", 150)
    ok = len(state.get("summary", "")) <= max_len
    state["_ok"] = ok
    state.setdefault("log", []).append(f"length_check → {ok}")

TOOLS["split_text"] = split_text
TOOLS["generate_summaries"] = generate_summaries
TOOLS["merge_summaries"] = merge_summaries
TOOLS["refine_summary"] = refine_summary
TOOLS["length_check"] = length_check
