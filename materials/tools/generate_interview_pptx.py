# -*- coding: utf-8 -*-
"""Generate Interview.pptx presentation.

Routes directly to generate_interview_pptx_vivid.py which incorporates
Irasutoya illustrations, Hero Card vocabulary layouts, dynamic turn-by-turn
character dialogue scene layouts with speech bubbles, and full script review slides.
"""

import os
import sys

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding='utf-8')

SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
VIVID_SCRIPT = os.path.join(SCRIPT_DIR, "generate_interview_pptx_vivid.py")

if __name__ == "__main__":
    from generate_interview_pptx_vivid import main
    main()
