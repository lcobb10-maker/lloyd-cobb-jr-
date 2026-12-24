"""Original fictional evidence reconciliation; not an OCR engine."""
from dataclasses import dataclass
@dataclass(frozen=True)
class Result:
    text: str
    boxes: tuple[tuple[int,int,int,int], ...]
    unknown: int = 0

def accept(observed: Result, expected: Result, width: int, height: int) -> bool:
    if type(width) is not int or type(height) is not int or width <= 0 or height <= 0:
        return False
    if observed.unknown != 0 or expected.unknown != 0 or not expected.text.strip():
        return False
    if not expected.boxes or len(expected.boxes) != len(expected.text.split()):
        return False
    if observed.text != expected.text or observed.boxes != expected.boxes:
        return False
    for box in observed.boxes:
        if len(box) != 4 or any(type(v) is not int for v in box):
            return False
        x,y,w,h = box
        if min(x,y)<0 or min(w,h)<1 or x+w>width or y+h>height:
            return False
    return True

if __name__ == '__main__':
    known = Result('READ PAGE', ((4,4,16,7),(24,4,16,7)))
    tests = [
        (known, known, True),
        (Result('',()), known, False),
        (Result('READ P?GE', known.boxes,1), known, False),
        (Result('PAGE READ',known.boxes), known, False),
        (Result(known.text,tuple(reversed(known.boxes))), known, False),
        (Result('READ',((90,4,20,7),)),Result('READ',((90,4,20,7),)),False),
    ]
    for observed,expected,want in tests:
        assert accept(observed,expected,100,60) is want
    print(f'{len(tests)} fictional reconciliation checks passed')
