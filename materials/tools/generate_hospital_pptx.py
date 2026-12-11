# -*- coding: utf-8 -*-
"""Generate Hospital.pptx presentation.

Routes directly to generate_hospital_pptx_vivid.py which incorporates
Irasutoya illustrations, Hero Card vocabulary layouts, and turn-by-turn dynamic
avatar character dialogue scene layouts with callout speech bubbles.
"""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")

if __name__ == "__main__":
    from generate_hospital_pptx_vivid import main
    main()
