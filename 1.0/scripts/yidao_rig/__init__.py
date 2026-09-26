# -*- coding: utf-8 -*-
"""YiDao Rig Maya package."""

__version__ = '1.0.0'


def show_controller_tool():
    from .utilities.controller import controller_tool
    return controller_tool.show()


def show_mirror_joints():
    from .utilities.joints import mirror_joints_tool
    return mirror_joints_tool.run()


def show_attribute_cleanup():
    from .utilities.attributes import attribute_cleanup_tool
    return attribute_cleanup_tool.run()


def show_attribute_connection():
    from .utilities.attributes import attribute_connection_tool
    return attribute_connection_tool.run()


def show_joint_match():
    from .utilities.joints import joint_match_tool
    return joint_match_tool.run()


def show_skin_weight_tool():
    from .utilities.skin import skin_weight_tool
    return skin_weight_tool.run()


def show_select_weight_joints():
    from .utilities.skin import select_weight_joints_tool
    return select_weight_joints_tool.run()


def show_select_weighted_models():
    from .utilities.skin import select_weighted_models_tool
    return select_weighted_models_tool.run()


def show_bind_pose_tool():
    from .utilities.skin import bind_pose_tool
    return bind_pose_tool.run()


def show_naming():
    from .utilities.naming import naming_tool
    return naming_tool.run()


def reload_all_tools():
    from .launcher import reload_all_tools as _reload_all_tools
    return _reload_all_tools()


# Compatibility alias retained for existing shelf buttons and scripts.
def reload_controller_tool():
    return reload_all_tools()
