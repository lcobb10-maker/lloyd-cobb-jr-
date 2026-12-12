"""Public editorial schema; drafts only until independently verified."""
from dataclasses import dataclass
from enum import Enum
import hashlib,json,re
class Desk(str,Enum):
 BEAUTY="Beauty Alchemy"
 TECH="Nerd Tech"
 DAD="Dad Gadgets"
 BUSINESS="Businesswoman Tips"
 READER="Reader Pulse"
 GYM="Gym Vibes"
 FIT="FitRemix"
AGENTS={d:{"agent_id":"desk-"+d.name.lower(),"autonomous_dispatch":False} for d in Desk}
FORMATS=("truth-decay","price-durability","policy-counterfactual","product-teardown","steelman","silent-failure","reader-twin","premortem","hidden-contract","community-telemetry")
BEAUTY={"retinoid":"RETINOID / TOLERANCE","retinol":"RETINOID / TOLERANCE","aha":"ACID / IRRITATION","bha":"ACID / IRRITATION","benzoyl peroxide":"OXIDIZER / TOLERANCE","vitamin c":"FORMULATION / STABILITY","niacinamide":"FORMULATION / TOLERANCE","sunscreen":"UV / LABEL","pilling":"APPLICATION / FORMULATION"}
def beauty_tags(text):
 return sorted({v for k,v in BEAUTY.items() if re.search(r"(?<!\w)"+re.escape(k)+r"(?!\w)",text,re.I)})
def digest(obj):
 return hashlib.sha256(json.dumps(obj,sort_keys=True,ensure_ascii=False,allow_nan=False).encode()).hexdigest()
def draft(desk,fmt,headline,claims):
 if not isinstance(desk,Desk) or fmt not in FORMATS:raise ValueError("UNKNOWN_SCHEMA")
 if not isinstance(headline,str) or not headline.strip():raise ValueError("HEADLINE_REQUIRED")
 if not isinstance(claims,list):raise ValueError("CLAIMS_REQUIRED")
 for c in claims:
  if not isinstance(c,dict) or not isinstance(c.get("text"),str) or not c["text"].strip():raise ValueError("INVALID_CLAIM")
  if not isinstance(c.get("source_receipts"),list) or not c["source_receipts"]:raise ValueError("MISSING_EVIDENCE")
  for r in c["source_receipts"]:
   if not isinstance(r,str) or not re.fullmatch(r"[0-9a-f]{64}",r):raise ValueError("INVALID_RECEIPT")
 payload={"desk":desk.value,"format":fmt,"headline":headline,"claims":claims,"tags":beauty_tags(headline+" "+" ".join(c["text"] for c in claims)) if desk==Desk.BEAUTY else [],"state":"DRAFT_ONLY"}
 return {"payload":payload,"sha256":digest(payload)}
def publication_gate(record):
 # No trusted Watchtower connector or independently authenticated receipt store in this public repo.
 # Never accept caller-supplied PASS, hashes or booleans as authority.
 raise PermissionError("WATCHTOWER_AUTHORITY_NOT_CONFIGURED")
