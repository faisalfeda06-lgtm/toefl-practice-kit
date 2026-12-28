import argparse,re
from pathlib import Path

def word_count(text):
    return len(re.findall(r"\b[\w]+(?:['’\-][\w]+)*\b",text,re.UNICODE))
def report(text,minutes):
    if minutes<=0:raise ValueError("Minutes must be positive")
    n=word_count(text);return {"words":n,"words_per_minute":round(n/minutes,1)}
PROMPTS=["Describe one habit that improves your ability to learn. Explain why.","Should universities provide free public lectures online? Give your reasons.","Compare working independently and in a team on a project."]
if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--essay");p.add_argument("--minutes",type=float,default=10);a=p.parse_args()
    if a.essay:print(report(Path(a.essay).read_text(encoding="utf8"),a.minutes))
    else:print("\n".join(PROMPTS))
