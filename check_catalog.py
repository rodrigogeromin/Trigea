from pathlib import Path
import tomllib, re
ROOT=Path(__file__).resolve().parent
def validate():
    errors=[]; personas={}; skills=set()
    for p in (ROOT/"skills").glob("*/SKILL.md"):
        s=p.read_text(encoding="utf-8")
        if not s.startswith("---\n") or not re.search(r"^name: "+re.escape(p.parent.name)+r"$",s,re.M) or not re.search(r"^description: .+",s,re.M):
            errors.append(f"Invalid skill frontmatter: {p}")
        skills.add(p.parent.name)
    for p in (ROOT/"personas").glob("*/persona.toml"):
        d=tomllib.loads(p.read_text(encoding="utf-8"))["persona"]
        personas[d["id"]]=set(d["skills"])
        if not (p.parent/d["instructions"]).is_file(): errors.append(f"Missing persona instructions: {p}")
        for skill in d["skills"]:
            if skill not in skills: errors.append(f"{d['id']}: missing {skill}")
    for p in (ROOT/"workflows").rglob("*.toml"):
        d=tomllib.loads(p.read_text(encoding="utf-8"))
        for step in d.get("steps",[]):
            if step.get("skill") not in personas.get(step.get("persona"),set()):
                errors.append(f"{p.name}: invalid persona/skill {step}")
    return errors
if __name__=="__main__":
    errors=validate()
    print("\n".join(errors) if errors else "Catalog references valid")
    raise SystemExit(bool(errors))
