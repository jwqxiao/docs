import sys
mode=sys.argv[1]  # 'br' brackets or 'sup'
def m(*ns):
    if mode=='br': return ''.join(f'<b class="m">[{n}]</b>' for n in ns)
    return '<sup class="m">'+',<span class=c></span>'.join(str(n) for n in ns)+'</sup>'
P16=[ # (top_line_index_y, lines)
 (870,["In this year’s AI 100 cohort, <strong>35 companies report at least $100 million</strong> in",
  "revenue or annualized run rate, up from 14 last year, and 23 report at least",
  f"$200 million, compared with just three in the 2025 cohort (Exhibit 1).{m(3)}",
  "Revenue milestones that distinguished last year’s leaders are beginning to",
  "look more like table stakes for the top AI companies."]),
 (1048,["The early leaders have also continued to grow at a rapid pace, representing",
  "a new tier of AI giants. Cursor generates more than $4 billion in annualized",
  f"revenue,{m(4)} Fireworks AI has passed $1 billion,{m(5)} and ElevenLabs has passed",
  f"$500 million.{m(6)} Harvey has passed $400 million and Glean has reached",
  f"$300 million.{m(7)} Last year, Cursor and ElevenLabs were among the exceptions",
  "we pointed to when explaining AI’s commercial potential. The same pace of",
  "growth now shows up in products that launched this year. Viktor, an AI",
  "coworker that works inside Slack and Microsoft Teams, went from launch to",
  "a $50 million annualized run rate in seven months, through self-serve sign-",
  f"ups.{m(8,9)}"]),
 (1384,["Among AI 100 companies with disclosed revenue figures, the median rose",
  f"from $16 million to $100 million (Exhibit 2).{m(10)} The 25th, 75th, and 90th",
  "percentiles increased by roughly five to seven times as well. This wasn’t just"])]
P17=[(652,["driven by top companies, but everyone else in the index, <strong>highlighting that the</strong>",
  f"<strong>entire revenue distribution has moved upward.</strong>{m(11)}"])]
css='''@font-face{font-family:I;src:url(inter.ttf);font-weight:400}@font-face{font-family:I;src:url(inter600.ttf);font-weight:600}
body{margin:0;background:#fff;width:612px;height:792px;position:relative}
.p{position:absolute;font:10px/16px I;color:#080a11;white-space:pre;letter-spacing:0.004px}strong{font-weight:600}
.m{color:#4657ea;font-weight:400}
sup.m{font-size:6.3px;line-height:0;vertical-align:0;position:relative;top:-3.7px;margin-left:-.25px}
.c{display:inline-block;width:0}'''
def page(P,left,name,dy):
    h=''.join(f'<div class="p" style="left:{left}px;top:{(y/2)+dy}px">'+'\n'.join(L)+'</div>' for y,L in P)
    open(name,'w').write(f'<!DOCTYPE html><html><head><style>{css}</style></head><body>{h}</body></html>')
dy=float(sys.argv[2]) if len(sys.argv)>2 else 0
page(P16,180,f'p16_{mode}.html',dy); page(P17,int(sys.argv[3]) if len(sys.argv)>3 else 200,f'p17_{mode}.html',dy)
