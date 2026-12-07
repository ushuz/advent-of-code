# part 1 example
s = """
rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???
"""

# part 2 example
s = """
rro??
?g
?g???
??r?????
??g?
??
yy?v?o
???v
b?g??
?y??v?or
????r?o
??
?????
?r??v?r
"""

s = open("input.txt").read()

barcodes = s.strip().splitlines()

colors = "roygbv"

def repair(barcode) -> int:
    import itertools
    import re
    # seen = set()
    cur = ""
    few = len(barcode)
    for ins in itertools.accumulate(barcode):
        # stop when fewest possible length is reached
        len_ins = len(ins)
        if len_ins >= few: break
        # slice barcode by len_ins
        # collect all non-"?" characters at each position for the current prefix length
        positions = [set() for _ in range(len_ins)]
        for bat in itertools.batched(barcode, len_ins):
            for idx, ch in enumerate(bat):
                if ch != "?": positions[idx].add(ch)
        # if any position has more than one possible character, there won't be a full match
        if any(len(pos) > 1 for pos in positions): continue
        # reconstruct ins2 from positions, empty pos become "?"
        ins2 = "".join(pos.pop() if pos else "?" for pos in positions)
        # generate all possible combinations
        matrix = [c if c in colors else colors for c in ins2]
        # iterate over all possible combinations
        for ins_ in itertools.product(*matrix):
            ins_ = "".join(ins_)
            # if ins_ in seen: continue
            # seen.add(ins_)
            repeat = (ins_ * (len(barcode) // len(ins_) + 1))[:len(barcode)]
            print(f"{ins_=} {few=}")
            if re.fullmatch(barcode.replace("?", "."), repeat) and len(ins_) < few:
                cur = ins_
                few = len(ins_)
                break
    print(f"{cur=} {few=}")
    return few

# part 1

total = 0
for barcode in barcodes:
    total += repair(barcode)
print(f"{total=}")

# part 2

barcode = "".join(barcodes)
print(f"{repair(barcode)=}")
