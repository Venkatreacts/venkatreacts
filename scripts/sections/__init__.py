"""Each section module exposes build(theme, data) -> {asset_name: svg}."""
from sections import (buttons, constellation, dividers, dossier, footer, hero, identity, journey_map, lab, lights, notebook,
                      observatory, papers, patches, sidequests, stack, terminal, upside_down)

SECTIONS = [hero.build, buttons.build, dividers.build, lab.build, identity.build, terminal.build, patches.build, dossier.build, papers.build, observatory.build,
            constellation.build, stack.build, upside_down.build, lights.build, notebook.build, notebook.apple,
            journey_map.build, sidequests.build, footer.build]
