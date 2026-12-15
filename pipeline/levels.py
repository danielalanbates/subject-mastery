# Copyright (c) 2026 Daniel Bates / Bates LLC. All rights reserved.
# help@batesai.org · https://batesai.org
"""Course levels and the walk over a subject's topic tree.

A subject's own top-level modules are the entry-level college path. The upper-division and master's
paths are "level nodes": top-level modules that carry a "level" and hold their own modules (CONTRACT,
"Levels"). A level node with "status": "planned" is written by the lesson writer but left out of the
built site until it is complete.
"""

INTRO, ADVANCED, MASTERS = "intro", "advanced", "masters"

LEVELS = {
    INTRO: {"rank": 0, "audience": "entry-level college"},
    ADVANCED: {
        "rank": 1,
        "title": "Upper Division",
        "node_id": "m81-upper-division",
        "audience": "upper-division undergraduate (third and fourth year majors)",
        "brief": "the upper-division courses a major takes in the third and fourth years",
    },
    MASTERS: {
        "rank": 2,
        "title": "Master's Level",
        "node_id": "m91-masters-level",
        "audience": "first-year master's degree (graduate students who finished an undergraduate major)",
        "brief": "the core and common elective courses of a master's degree",
    },
}


def leaf_groups(subject):
    """Every module that holds lessons itself, depth first in tree order, as (id path, module, level).

    The order matches pipeline/build.py walk_modules and web/js/tree.js.
    """
    def walk(node, path, level):
        for module in node.get("modules", []) or []:
            here = path + [module["id"]]
            inner = module.get("level") or level
            if module.get("lessons"):
                yield here, module, inner
            yield from walk(module, here, inner)
    yield from walk(subject, [], INTRO)


def drop_planned(node):
    """Remove planned level nodes (and anything else marked planned) from a subject tree, in place."""
    if "modules" not in node:
        return
    node["modules"] = [m for m in node["modules"] if m.get("status") != "planned"]
    for module in node["modules"]:
        drop_planned(module)
