"""papers.json -> network/README.md（GitHub 上可直接阅读的论文谱系）"""
import json
from pathlib import Path

here = Path(__file__).parent
D = json.loads((here / "papers.json").read_text(encoding="utf-8"))
ORDER = ["excite", "optics", "process", "basis", "absorb", "remove", "deep"]
TY = {"theory": "理论基础", "method": "方法继承", "verify": "实验验证",
      "follow": "后续发展", "alt": "竞争/对照", "critique": "批判检验"}
lanes = {l["id"]: l for l in D["lanes"]}
N = {n["id"]: n for n in D["nodes"]}
cell = lambda s: str(s or "").replace("|", r"\|").replace("\n", " ")

def link(n):
    if n.get("doi"):
        return f"[DOI](https://doi.org/{n['doi']})"
    return f"[链接]({n['url']})" if n.get("url") else "—"

out = ["# 论文知识谱系：纵向光场纳米加工",
       "",
       f"共 {len(D['nodes'])} 篇论文、{len(D['edges'])} 条关系，围绕 Li, Allegre & Li, *Light Sci. Appl.* 11, 339 (2022)。"
       "由 Claude 起草，Antigravity 审稿补充；标 🅰 的论文由 Antigravity 补充。所有 DOI 已经 Crossref 核对。",
       "",
       "**[▶ 打开交互版（调查板 + 时间线）](https://zkx1234567.github.io/longitudinal-field-review/network/)**",
       "",
       "![论文谱系调查板](../figures/paper_network_board.jpg)",
       "",
       "毛线颜色：🟥 竞争/对照　⬛ 批判检验　🟦 方法继承　⬜ 理论基础　🟩 实验验证　🟨 后续发展",
       ""]

out += ["## 目录", ""]
for lid in ORDER:
    ns = [n for n in D["nodes"] if n["lane"] == lid]
    out.append(f"- [{lanes[lid]['name']}](#{lanes[lid]['name']})（{len(ns)} 篇）")
out.append("- [全部关系](#全部关系)")
out.append("")

for lid in ORDER:
    l = lanes[lid]
    out += [f"## {l['name']}", "", f"*{l['desc']}*", ""]
    for n in sorted((n for n in D["nodes"] if n["lane"] == lid), key=lambda n: n["year"]):
        tag = " 🅰" if n.get("by") == "agy" else ""
        star = "⭐ " if n.get("center") else ""
        out += [f"### {star}{n['short']}{tag}", "",
                f"{n['authors']}. **{n['title']}**. {n['venue']}. {link(n)}", "",
                "| | |", "|---|---|",
                f"| 研究方向 | {cell(n.get('direction'))} |",
                f"| 创新点 | {cell(n.get('innovation'))} |",
                f"| 局限性 | {cell(n.get('limitation'))} |",
                f"| 与 Li 2022 的关系 | {cell(n.get('role'))} |"]
        rel = []
        for e in D["edges"]:
            if e["from"] == n["id"]:
                rel.append(f"→ {N[e['to']]['short']}（{TY[e['type']]}：{e['label']}）")
            elif e["to"] == n["id"]:
                rel.append(f"← {N[e['from']]['short']}（{TY[e['type']]}：{e['label']}）")
        if rel:
            out.append(f"| 关系 | {'<br>'.join(cell(r) for r in rel)} |")
        out.append("")

out += ["## 全部关系", "", "| 来源 | 关系 | 目标 | 说明 |", "|---|---|---|---|"]
for e in D["edges"]:
    out.append(f"| {N[e['from']]['short']} | {TY[e['type']]} | {N[e['to']]['short']} | {cell(e['label'])} |")
out.append("")
(here / "README.md").write_text("\n".join(out), encoding="utf-8", newline="\n")
print("README.md", len(out), "lines")
