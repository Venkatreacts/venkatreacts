"""Each section module exposes build(theme, data) -> {asset_name: svg}."""
from sections import (buttons, constellation, footer, hero, journey_map, lights, notebook, observatory, patches,
                      sidequests, stack, terminal, upside_down)

SECTIONS = [hero.build, buttons.build, terminal.build, patches.build, observatory.build, constellation.build,
            stack.build, upside_down.build, lights.build, notebook.build, notebook.apple, journey_map.build,
            sidequests.build, footer.build]
