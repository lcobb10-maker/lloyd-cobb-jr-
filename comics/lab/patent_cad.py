"""Generate OpenSCAD coupon fixtures and a simulation parameter manifest.
Geometry in mm. Research hypothesis only; no cosmetic efficacy claims.
"""
import itertools,json,hashlib,argparse
from pathlib import Path
def generate(out):
 out=Path(out);out.mkdir(parents=True,exist_ok=True)
 rows=[]
 for gap,texture,passes in itertools.product((0.1,0.2,0.4),(0,0.25,0.5),(1,3,5)):
  rows.append(dict(id=f"C{len(rows)+1:02}",film_gap_mm=gap,groove_depth_mm=texture,abrasion_passes=passes,substrate_mm=[50,30,3],status="UNTESTED"))
 scad="""// Research coupon and removable doctor-blade spacer; mm
gap=0.2; groove=0.25; pitch=2;
assert(gap>0 && gap<=0.4);
assert(groove>=0 && groove<=0.5);
module coupon(){
 difference(){
 cube([50,30,3]);
 if(groove>0) for(x=[2:pitch:48])
 translate([x,1,3-groove]) cube([0.5,28,groove+0.01]);
 }
}
module spacer(){difference(){cube([50,30,3+gap]);translate([2,2,-0.01])cube([46,26,4]);}}
coupon();
translate([55,0,0]) spacer();
"""
 (out/"coupon.scad").write_text(scad)
 for row in rows:
  (out/(row["id"]+".scad")).write_text(scad.replace("gap=0.2; groove=0.25;",f'gap={row["film_gap_mm"]}; groove={row["groove_depth_mm"]};'))
 manifest={"hypothesis":"Film retention and layering compatibility may trade off","factors":rows,"responses":["residue_mass_mg","transfer_mass_mg","coverage_fraction"],"replicates":5,"material_properties":"MEASURE_REQUIRED","status":"UNTESTED","publication":"BLOCKED_PENDING_WATCHTOWER"}
 (out/"manifest.json").write_text(json.dumps(manifest,indent=2))
 return manifest
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--output",required=True);generate(p.parse_args().output)
