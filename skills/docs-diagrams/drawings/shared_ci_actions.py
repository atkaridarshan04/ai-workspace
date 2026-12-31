"""shared-ci-actions."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from kit import *

# README
p = P('release-reach', 'One release updates the pipeline in every app repo', 'You merge a change to an action or a workflow into main. App repos do not see it yet. You start the release workflow, which runs the checks and creates a new tag, for example v1.3.0, that never moves. It also moves the tag v1 to the same commit. On its next run, every app repo calls the shared pipeline at v1, and the pipeline uses the actions at v1, so both are the new version. Nothing changes in the app repos.')
p.box(16, 66, 1068, 214, 'You release a change')
p.node(130, 158, 'github.svg', 'Merge to main', 'app repos see nothing yet', 1); p.node(420, 158, 'actions.svg', 'Release workflow', 'you start it, it runs the checks', 2)
p.card(690, 164, 176, 92, 'v1.3.0', 'new, never moves', n=3); p.card(950, 164, 176, 92, 'v1', 'moves to v1.3.0', c='cg', n=4)
p.line('M172 158H373', 'g'); p.line('M462 158H595', 'g'); p.line('M778 158H855', 'g')
p.box(16, 356, 1068, 280, 'Every app repo, on its next run', 'tb')
for y, t in zip((430, 502, 574), ('api', 'web', 'worker')): p.card(150, y, 210, 58, t)
for y in (430, 574): p.line(f'M255 {y}H320V502', arrow=False)
p.line('M255 502H320', arrow=False); p.line('M320 502H473', 'b'); p.line('M690 502H833', 'b')
p.text(394, 488, 'calls @v1', 'tb'); p.text(760, 488, 'uses @v1', 'tb')
p.card(585, 502, 210, 104, 'Pipeline', 'dev or QA', c='cb'); p.card(950, 502, 220, 150, 'Actions', 'scan', 'build', 'update the charts', c='cb')
p.line('M950 210V418', 'g'); p.line('M950 326H585V441', 'g'); p.text(768, 316, 'both are now the new version', 'tg')
p.run(('g', 'M172 158H420')); p.run(('g', 'M462 158H620')); p.run(('g', 'M778 158H870')); p.run(('g', 'M950 210V430'), ('g', 'M950 210V326H585V452'))
p.run(*(('b', 'M255 502H480' if y == 502 else f'M255 {y}H320V502H480') for y in (430, 502, 574))); p.run(('b', 'M690 502H840')); p.save(652)
