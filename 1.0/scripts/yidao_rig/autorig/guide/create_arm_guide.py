# -*- coding: utf-8 -*-
"""Create a simple YiDao Rig left-arm guide in Maya.

Usage inside Maya's Python Script Editor::

    import yidao_rig.autorig.guide.create_arm_guide as create_arm_guide
    create_arm_guide.create_left_arm_guide()

The script only creates the guide when ``arm_L0_guide_grp`` does not already
exist.  Existing scene content is not deleted.
"""
from __future__ import print_function

import maya.cmds as cmds


GUIDE_ROOT = "YD_GUIDE_GRP"
COMPONENT_ROOT = "arm_L0_guide_grp"


def _tag(node, role, component_id="arm_L0"):
    """Attach stable YiDao metadata to a guide transform."""
    attrs = (
        ("yd_role", role),
        ("yd_component_id", component_id),
        ("yd_component_type", "arm_2jnt"),
        ("yd_side", "L"),
    )
    for attr, value in attrs:
        if not cmds.attributeQuery(attr, node=node, exists=True):
            cmds.addAttr(node, longName=attr, dataType="string")
        cmds.setAttr("%s.%s" % (node, attr), value, type="string")


def _color(node, index):
    shapes = cmds.listRelatives(node, shapes=True, fullPath=True) or []
    for shape in shapes:
        cmds.setAttr(shape + ".overrideEnabled", 1)
        cmds.setAttr(shape + ".overrideColor", index)
        cmds.setAttr(shape + ".lineWidth", 2.0)


def _curve(name, points, parent=None, color=17, degree=1):
    node = cmds.curve(name=name, degree=degree, point=points)
    if parent:
        node = cmds.parent(node, parent)[0]
    _color(node, color)
    return node


def _circle_shape(name, normal, radius=3.0, parent=None, color=17):
    temp = cmds.circle(name=name + "_tmp", normal=normal, radius=radius,
                       sections=12, degree=1, constructionHistory=False)[0]
    if parent:
        for shape in cmds.listRelatives(temp, shapes=True, fullPath=True) or []:
            cmds.parent(shape, parent, shape=True, relative=True)
        cmds.delete(temp)
        _color(parent, color)
        return parent
    _color(temp, color)
    return temp


def _locator(name, position, parent, color=17, radius=3.0, role="position"):
    node = cmds.createNode("transform", name=name)
    cmds.xform(node, worldSpace=True, translation=position)
    _circle_shape(name, (1, 0, 0), radius, node, color)
    _circle_shape(name, (0, 1, 0), radius, node, color)
    _circle_shape(name, (0, 0, 1), radius, node, color)
    node = cmds.parent(node, parent)[0]
    _tag(node, role)
    return node


def _root_icon(name, parent):
    points = [
        (0, 0, 7), (5, 0, 3.5), (5, 0, -3.5), (0, 0, -7),
        (-5, 0, -3.5), (-5, 0, 3.5), (0, 0, 7),
        (0, 0, 3), (2, 0, 1.5), (2, 0, -1.5), (0, 0, -3),
    ]
    node = _curve(name, points, parent=parent, color=21)
    _tag(node, "component_root")
    return node


def _blade(name, position, parent):
    points = [(0, 0, 0), (0, 10, 0), (0, 0, 7), (0, 0, 0)]
    node = _curve(name, points, parent=parent, color=13)
    cmds.xform(node, worldSpace=True, translation=position)
    if not cmds.attributeQuery("bladeRollOffset", node=node, exists=True):
        cmds.addAttr(node, longName="bladeRollOffset", attributeType="double",
                     defaultValue=0.0, keyable=True)
    _tag(node, "blade")
    return node


def _pole_vector(name, position, parent):
    points = [
        (0, 0, 7), (5, 0, -4), (-5, 0, -4), (0, 0, 7),
        (0, 0, -7), (0, 0, 7), (5, 0, 4), (-5, 0, 4),
    ]
    node = _curve(name, points, parent=parent, color=18)
    cmds.xform(node, worldSpace=True, translation=position)
    _tag(node, "pole_vector")
    return node


def create_left_arm_guide(replace=False):
    """Create and return the left arm guide node names."""
    if cmds.objExists(COMPONENT_ROOT):
        if not replace:
            cmds.warning("[YiDao Rig] %s already exists; nothing was deleted." % COMPONENT_ROOT)
            cmds.select(COMPONENT_ROOT, replace=True)
            return [COMPONENT_ROOT]
        cmds.delete(COMPONENT_ROOT)

    guide_root = GUIDE_ROOT
    if not cmds.objExists(guide_root):
        guide_root = cmds.group(empty=True, name=GUIDE_ROOT)
        _tag(guide_root, "guide_root", "guide")

    component = cmds.group(empty=True, name=COMPONENT_ROOT, parent=guide_root)
    _tag(component, "component_group")
    root = _root_icon("arm_L0_root_gde", component)

    shoulder = _locator("arm_L0_shoulder_gde", (0, 150, 0), component,
                        role="shoulder")
    elbow = _locator("arm_L0_elbow_gde", (35, 145, 5), component,
                     role="elbow")
    wrist = _locator("arm_L0_wrist_gde", (70, 150, 0), component,
                     role="wrist")
    blade = _blade("arm_L0_blade_gde", (35, 145, 5), component)
    pole = _pole_vector("arm_L0_pv_gde", (35, 145, -45), component)
    display = _curve(
        "arm_L0_display_crv",
        [(0, 150, 0), (35, 145, 5), (70, 150, 0)],
        parent=component,
        color=1,
    )
    _tag(display, "display_curve")

    cmds.setAttr(component + ".visibility", 1)
    cmds.select([root, shoulder, elbow, wrist, blade, pole], replace=True)
    print("[YiDao Rig] Created left arm guide: %s" % component)
    return [component, root, shoulder, elbow, wrist, blade, pole, display]


if __name__ == "__main__":
    create_left_arm_guide()
