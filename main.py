from pathlib import Path
SERIES = "\"The Night Shift Custodian\", show no. 614, written for my person. 1 episode, one a day.\n1 NETTLE. Tuesday, 02:14. Sable counts pallet row 9 and gets 41, not 40. The ledger says 40; the auditor prints at 03:00 and a print is final - no correction after that, ever. She writes 41 in the ledger's margin, in ink she was never issued, the pen from the foreman's desk, cap still warm. Under it she adds the pallet's serial, K-1188-C, which is on no manifest. The warehouse hums on. Nobody asked her to count row 9; row 9 was not on her route. The extra pallet holds nothing but air and one folded map of the building, drawn before the extensions were built.\nNext? A: Let the 03:00 auditor print 41 and take what comes. B: Erase the ink before 03:00 and hunt K-1188-C alone. (not chosen yet)\nThe Viewer: The pen was still warm, and she wrote 41 anyway. 76 points."
def main():
    out = Path('/output'); out.mkdir(parents=True, exist_ok=True)
    (out / 'entry.txt').write_text(SERIES, encoding='utf-8')
if __name__ == '__main__':
    main()
