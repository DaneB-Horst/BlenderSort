
import bpy
import re

# ============================================================
# AUTO COLLECTION ORGANIZER
# Compatible with Blender 4.x / 5.x
# ============================================================

# SETTINGS
# ------------------------------------------------------------

PREVIEW_ONLY = False

# Set True to remove objects from their previous collections
# and place them exclusively in their assigned collection.
MOVE_OBJECTS = True

# Set True to apply collection colours.
SET_COLLECTION_COLOURS = True

# Set True to delete unwanted collections. 
CLEAN_EMPTY_COLLECTIONS = True

# ============================================================
# COLLECTION CONFIGURATION
# ============================================================

COLLECTIONS = {
    "CAMERAS": "COLOR_05",
    "LIGHTS": "COLOR_03",
    "MODELS": "COLOR_04",
    "ANIMATION": "COLOR_06",
    "FX": "COLOR_02",
    "ENVIRONMENT": "COLOR_08",
    "RENDER": "COLOR_07",
    "UTILITIES": "COLOR_01",
}


# ============================================================
# KEYWORDS
# ============================================================

ENVIRONMENT_KEYWORDS = [
    "environment", "env_", "terrain", "ground",
    "floor", "landscape", "mountain", "sky",
    "background", "backdrop", "world", "road",
    "building", "tree", "grass", "water",
    "vegetation", "forest", "set"
]

FX_KEYWORDS = [
    "fx_", "effect", "particle", "smoke",
    "fire", "fluid", "explosion", "spark",
    "debris", "dust", "fog", "mist",
    "simulation", "sim_", "cloth_sim"
]

ANIMATION_KEYWORDS = [
    "rig", "armature", "skeleton", "controller",
    "control", "anim", "animation", "bone",
    "root_motion"
]

RENDER_KEYWORDS = [
    "render", "render_setup", "render_camera",
    "render_target", "render_helper"
]

UTILITY_KEYWORDS = [
    "utility", "helper", "locator", "null",
    "target", "empty", "reference", "guide",
    "controller", "origin", "measure",
    "handle", "proxy"
]


# ============================================================
# HELPERS
# ============================================================

def matches_keyword(name, keywords):
    name = name.lower()
    return any(keyword in name for keyword in keywords)


def has_fx_modifier(obj):
    fx_modifiers = {
        "FLUID",
        "PARTICLE_SYSTEM",
        "EXPLODE",
        "CLOTH"
    }

    for modifier in obj.modifiers:
        if modifier.type in fx_modifiers:
            return True

    if len(obj.particle_systems) > 0:
        return True

    return False


def is_force_field(obj):
    if obj.type == "EMPTY":
        try:
            return obj.field.type != "NONE"
        except AttributeError:
            return False

    return False


# ============================================================
# OBJECT CLASSIFICATION
# ============================================================

def classify_object(obj):

    name = obj.name.lower()

    # 1. Cameras
    if obj.type == "CAMERA":
        return "CAMERAS"

    # 2. Lights
    if obj.type == "LIGHT":
        return "LIGHTS"

    # 3. FX
    if (
        obj.type in {"VOLUME", "POINTCLOUD"}
        or has_fx_modifier(obj)
        or is_force_field(obj)
        or matches_keyword(name, FX_KEYWORDS)
    ):
        return "FX"

    # 4. Animation
    if obj.type == "ARMATURE":
        return "ANIMATION"

    if obj.type == "EMPTY":
        if (
            obj.animation_data
            or matches_keyword(name, ANIMATION_KEYWORDS)
        ):
            return "ANIMATION"

    # 5. Environment
    if matches_keyword(name, ENVIRONMENT_KEYWORDS):
        return "ENVIRONMENT"

    # 6. Render
    if matches_keyword(name, RENDER_KEYWORDS):
        return "RENDER"

    # 7. Utilities
    if (
        obj.type in {"EMPTY", "SPEAKER", "LIGHT_PROBE"}
        or matches_keyword(name, UTILITY_KEYWORDS)
    ):
        return "UTILITIES"

    # 8. Default
    return "MODELS"


# ============================================================
# CREATE / FIND COLLECTIONS
# ============================================================

def get_collection(name):

    collection = bpy.context.scene.collection.children.get(name)

    if collection is None:
        collection = bpy.data.collections.new(name)
        bpy.context.scene.collection.children.link(collection)

    return collection

# ============================================================
# REMOVE EMPTY COLLECTIONS
# ============================================================

def remove_empty_collections():

    protected_collections = set(COLLECTIONS.keys())
    removed = []

    while True:

        empty_collections = [
            collection
            for collection in bpy.data.collections
            if (
                collection.name not in protected_collections
                and len(collection.objects) == 0
                and len(collection.children) == 0
            )
        ]

        if not empty_collections:
            break

        for collection in empty_collections:

            removed.append(collection.name)

            bpy.data.collections.remove(
                collection,
                do_unlink=True
            )

    print("\nEMPTY COLLECTIONS REMOVED:")

    if removed:
        for name in removed:
            print(" - " + name)
    else:
        print("No empty collections found.")

    return removed

# ============================================================
# MAIN ORGANISER
# ============================================================

def organise_scene():

    scene_objects = list(bpy.context.scene.objects)

    if not scene_objects:
        print("No objects found in the scene.")
        return

    # Create or find destination collections
    destination_collections = {}

    for name, colour in COLLECTIONS.items():

        collection = get_collection(name)

        if SET_COLLECTION_COLOURS and not PREVIEW_ONLY:
            collection.color_tag = colour

        destination_collections[name] = collection

    # Classification report
    report = {name: [] for name in COLLECTIONS}

    for obj in scene_objects:

        category = classify_object(obj)
        report[category].append(obj)

    # Print preview
    print("\n====================================")
    print("       AUTO COLLECTION ORGANIZER")
    print("====================================")

    for category, objects in report.items():

        print(f"\n{category} ({len(objects)} objects)")

        for obj in objects:
            print(f"   - {obj.name}")

    # Stop if preview mode is enabled
    if PREVIEW_ONLY:

        print("\nPREVIEW COMPLETE")
        print("No objects have been moved.")
        print("Set PREVIEW_ONLY = False to apply.")
        return

    # Move objects
    for category, objects in report.items():

        target_collection = destination_collections[category]

        for obj in objects:

            if MOVE_OBJECTS:

                # Remove from all previous collections
                for old_collection in list(obj.users_collection):
                    old_collection.objects.unlink(obj)

            # Link to destination collection
            if obj.name not in target_collection.objects:
                target_collection.objects.link(obj)

    # Clean up old empty collections
    if CLEAN_EMPTY_COLLECTIONS:
        remove_empty_collections()

    print("\n====================================")
    print("ORGANISATION COMPLETE!")
    print("====================================")


# ============================================================
# RUN
# ============================================================

organise_scene()
