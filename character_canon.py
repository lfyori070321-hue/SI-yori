#!/usr/bin/env python3
"""Source of truth for yori, an original pure-text anime character design.

License: Creative Commons Attribution-NonCommercial-ShareAlike 4.0 International
(CC BY-NC-SA 4.0). See the LICENSE file in this repository.

This module contains character-design parameters only:
  1. CANON      — hair, face, body, outfit, accessories, pose, expressions.
  2. INVARIANTS — machine-checked design rules: counts, colors, materials, structures.
  3. TEXT EXPORTS — natural-language character sheets and wardrobe specifications.

Zero third-party dependencies.

Examples:
    python character_canon.py
    python character_canon.py --spec-only
    python character_canon.py --json > character_canon.json
"""

from __future__ import annotations

import argparse
import json
from dataclasses import asdict, dataclass, field
from typing import Any


# ---------------------------------------------------------------------------
# 1. CANON — edit values here; everything downstream is compiled from these parameters
# ---------------------------------------------------------------------------


@dataclass(frozen=True)
class Hair:
    cut: str = (
        "short, airy, choppy Japanese-anime feather cut; light close-to-the-head crown; "
        "front sides around chin length; back tapers neatly to the nape"
    )
    color: str = "bright warm pale champagne-peach blonde with clear peach-gold highlights"
    texture: str = (
        "straight, slightly tousled, piecey razor-cut feathered strands with delicate flyaways; "
        "a few crisp light tips flick softly outward around the cheeks and ears"
    )
    fringe: str = (
        "messy off-centre part with a small glimpse of forehead; thin, uneven, see-through wispy bangs "
        "fall across the forehead and stop just above the eyebrows; both eyes and both eyebrows stay visible"
    )
    non_canonical_variants: tuple[str, ...] = (
        "curly hair",
        "permed waves",
        "oversized fluffy pageboy",
        "mushroom-shaped bob",
        "long hair",
        "bangs covering the eyes",
        "ash-brown or greige hair",
    )


HAIR = Hair()


@dataclass(frozen=True)
class EyesAndFace:
    eyes: str = (
        "narrow, half-lidded, warm golden amber-brown eyes with delicate lashes, "
        "soft translucent highlights and fine warm eyeliner"
    )
    skin: str = "fair luminous porcelain skin with a faint peach blush"
    mouth: str = "small closed mouth with a faintly pouting neutral lip line"
    expression: str = "calm, cool, proud, slightly detached, unsmiling"
    three_quarter_portrait: str = (
        "shoulders at three-quarter angle, head tilted slightly toward her right shoulder, "
        "chin lightly lifted, cool self-assured sideways glance, only the faintest knowing "
        "upward curve at one corner of the closed lips, a restrained almost imperceptible half-smile"
    )


EYES_AND_FACE = EyesAndFace()


@dataclass(frozen=True)
class Body:
    name: str = "yori"
    gender: str = "female"
    presentation: str = "tall, slender, androgynous young adult woman"
    height_cm: int = 175
    heads_tall: float = 7.0
    build: str = (
        "narrow shoulders, slim waist, long straight legs, lean lightly toned frame, modest bust"
    )

    @property
    def statement(self) -> str:
        return (
            f"{self.name}, {self.presentation} ({self.gender}), {self.height_cm} cm, about {self.heads_tall:g} "
            f"heads tall; {self.build}"
        )


BODY = Body()


@dataclass(frozen=True)
class GarmentLayer:
    layer_id: str
    name: str
    color: str
    material: str
    construction: str


INNER = GarmentLayer(
    layer_id="layer_1_inner",
    name="fitted high-neck long-sleeve base top",
    color="matte black",
    material="solid thin matte silk knit",
    construction=(
        "plain smooth closed turtleneck, fitted body and fitted long sleeves, no cutouts, "
        "no gloss, no harness, no decorative seams; visible at the throat and inside the deep V"
    ),
)

MIDDLE = GarmentLayer(
    layer_id="layer_2_middle",
    name="tailored button-up satin shirt",
    color="cool silvery-taupe",
    material="satin fabric with soft restrained sheen",
    construction=(
        "classic pointed collar worn open into a deep V-neck, small buttons down the center front, "
        "gently fitted body tucked neatly into the trousers, slightly puffed long sleeves, "
        "no bow, no ruffles; not a loose blouse"
    ),
)

OUTER = GarmentLayer(
    layer_id="layer_3_outer",
    name="open oversized lantern-sleeve jacket",
    color="warm ivory",
    material="matte pure cotton, soft structured, never shiny",
    construction=(
        "hip-length; one large folded cape-like shawl collar lying wide across both shoulders "
        "and upper back, clean rectangular sailor collar flap at the back, pointed outer collar tips; "
        "front hangs open in a deep V with a simple single row of large pale ivory round buttons; "
        "hem around the hips; both sleeves long, hugely voluminous puffy lantern sleeves gathered "
        "at shoulders and ballooning before narrowing into broad structured pale cuffs with one plain button; "
        "subtle tone-on-tone pale grey-white contour-line / topographic swirl pattern covers both puffed sleeves"
    ),
)

TOP_LAYERS: tuple[GarmentLayer, ...] = (INNER, MIDDLE, OUTER)

TROUSERS = GarmentLayer(
    layer_id="bottoms",
    name="high-waisted technical jogger cargo trousers",
    color="deep dark graphite-taupe charcoal, clearly much darker than the ivory jacket",
    material="matte technical fabric, never satin, never cream or beige",
    construction=(
        "roomy through hips and thighs, tapering smoothly to gathered elastic ankle cuffs with "
        "wide matte dark brown-black cuff bands; soft large folds at knees and ankles; "
        "one slim vertical silver-grey zipper trim on each outer upper thigh; plain waistband; "
        "no suspenders, no hanging ribbons, no extra pockets, no palazzo silhouette"
    ),
)

GLOVES = GarmentLayer(
    layer_id="gloves",
    name="plain fitted fingerless gloves",
    color="solid matte black",
    material="soft matte stretch fabric",
    construction=(
        "wrist-length, solid black everywhere except exactly one small clean pale diamond-shaped cutout "
        "on the back of each glove; no white panels, no cross straps, no knuckle armor, no wrist wraps"
    ),
)

BOOTS = GarmentLayer(
    layer_id="boots",
    name="chunky mid-calf combat boots",
    color="matte black leather",
    material="smooth black leather upper, thick black rubber lug sole",
    construction=(
        "rounded toes, plain practical upper panels, two wide horizontal buckle straps with small "
        "rectangular brushed-silver buckles per boot; no elaborate lacing web, no extra chrome buckles, "
        "no pointed toes, no heel spikes"
    ),
)

OUTFIT: tuple[GarmentLayer, ...] = (INNER, MIDDLE, OUTER, TROUSERS, GLOVES, BOOTS)


@dataclass(frozen=True)
class Accessory:
    accessory_id: str
    name: str
    count: int
    placement: str
    description: str


ACCESSORIES: tuple[Accessory, ...] = (
    Accessory(
        accessory_id="necklace",
        name="fine silver chain necklace",
        count=1,
        placement="around the neck over the black high collar",
        description="one thin fine silver chain with one tiny circular ring pendant",
    ),
    Accessory(
        accessory_id="belt",
        name="narrow black webbed belt",
        count=1,
        placement="at the natural waist",
        description=(
            "one plain black webbed belt with one rectangular brushed-silver quick-release buckle"
        ),
    ),
    Accessory(
        accessory_id="hip_pouch",
        name="small boxy square flap pouch",
        count=1,
        placement=(
            "character's LEFT hip only; viewer's right in a front view; viewer's left in a back view"
        ),
        description=(
            "matte black rectangular flap pouch with plain flap closure, hung from the belt by "
            "one silver clip/carabiner; exactly one pouch in the entire character design"
        ),
    ),
)

SHIRT_LABEL = "one tiny dark rectangular cloth label on the left chest of the satin shirt"

HARDWARE = "All metal hardware is brushed silver"

COLORS: dict[str, str] = {
    "hair": HAIR.color,
    "eyes": "warm golden amber-brown with translucent highlights",
    "skin": "fair porcelain with faint peach blush",
    "jacket": OUTER.color,
    "shirt": MIDDLE.color,
    "inner_top": INNER.color,
    "trousers": "deep dark graphite-taupe charcoal",
    "gloves": "matte black",
    "pouch_belt_boots": "matte black",
    "metal": "brushed silver",
}


@dataclass(frozen=True)
class Pose:
    pose_id: str
    name: str
    description: str
    front_view: str
    side_view: str
    back_view: str
    tags: tuple[str, ...] = field(default_factory=tuple)


POSES: dict[str, Pose] = {
    "signature_walk": Pose(
        pose_id="signature_walk",
        name="relaxed mid-step walk, left hand at hip",
        description=(
            "frozen relaxed mid-step walking pose: left leg steps forward with the boot planted flat; "
            "right leg trails behind with the heel lightly raised; left arm bent with the black "
            "fingerless-gloved left hand resting lightly at her left hip beside the small square pouch, "
            "bare fingers relaxed and gracefully draped downward; right arm hangs straight down at her side "
            "with bare fingertips loosely relaxed"
        ),
        front_view=(
            "faces the viewer directly, cool half-lidded amber eyes looking straight ahead, "
            "small closed mouth, calm aloof expression"
        ),
        side_view=(
            "clean right-facing side profile; near left hand rests on her hip, right arm hidden behind "
            "her body, eye gently closed, face serene and cool"
        ),
        back_view=(
            "back of her head, plain ivory jacket back and folded cape collar, left elbow bent toward "
            "the pouch on her left hip, right hand hanging down, face hidden"
        ),
        tags=("canonical", "signature"),
    )
}


@dataclass(frozen=True)
class ExpressionPreset:
    preset_id: str
    label: str
    description: str


EXPRESSIONS: tuple[ExpressionPreset, ...] = (
    ExpressionPreset(
        preset_id="cold_neutral",
        label="冷淡平静 / default",
        description=(
            "upright head, direct steady cold gaze through half-lidded golden eyes, "
            "calm neutral closed mouth, coolly composed"
        ),
    ),
    ExpressionPreset(
        preset_id="faint_smirk",
        label="似笑非笑 / restrained knowing smirk",
        description=(
            "head tilted slightly toward her right shoulder, half-lidded eyes glancing sideways, "
            "one corner of her closed lips subtly lifted in a faint knowing amused smirk"
        ),
    ),
    ExpressionPreset(
        preset_id="tired_soft",
        label="倦怠垂眸 / eyes closed",
        description=(
            "head tilted slightly down and to the side, eyes gently closed, long lashes resting, "
            "brows relaxed, lips softly closed, quiet tired tender detached expression"
        ),
    ),
)


# ---------------------------------------------------------------------------
# 2. INVARIANTS — machine-checkable rules; add a regression test when drift occurs
# ---------------------------------------------------------------------------


INVARIANTS: dict[str, Any] = {
    "character_name": "yori",
    "upper_body_layer_count": 3,
    "total_bags_in_character_design": 1,
    "bag_side": "character's left hip",
    "belt_count": 1,
    "necklace_count": 1,
    "left_sleeve_pattern": "tone-on-tone contour-line swirl",
    "right_sleeve_pattern": "tone-on-tone contour-line swirl",
    "both_sleeves_patterned": True,
    "pouch_absent_on_right_hip": True,
    "outer_color": "warm ivory",
    "trousers_are_dark": True,
    "hardware_surface": "brushed silver",
}


def validate() -> None:
    """Fail loudly if a later edit violates a known canonical design rule."""

    assert BODY.name == INVARIANTS["character_name"] == "yori", (
        "Character name must stay lowercase 'yori'."
    )
    top_layers = [g for g in OUTFIT if g.layer_id.startswith("layer_")]
    assert len(top_layers) == INVARIANTS["upper_body_layer_count"], (
        "Upper body must remain exactly three layers (inner, middle shirt, outer jacket)."
    )
    bags = [a for a in ACCESSORIES if a.accessory_id == "hip_pouch"]
    assert len(bags) == 1 and bags[0].count == INVARIANTS["total_bags_in_character_design"], (
        "Exactly ONE pouch total. The from-scratch character parameters place it on the left hip only."
    )
    assert "LEFT hip only" in bags[0].placement
    assert "MATTE" in OUTER.material.upper() and "COTTON" in OUTER.material.upper()
    assert "DEEP DARK" in TROUSERS.color.upper()
    assert "warm ivory" in COLORS["jacket"]
    assert "graphite-taupe" in COLORS["trousers"]
    assert "straight, slightly tousled" in HAIR.texture
    assert "above the eyebrows" in HAIR.fringe
    assert "curly hair" in HAIR.non_canonical_variants
    assert len(EXPRESSIONS) == 3


# ---------------------------------------------------------------------------
# 3. TEXT EXPORTERS — canon data -> natural-language character parameter sheets
# ---------------------------------------------------------------------------


def garment_sentence(g: GarmentLayer) -> str:
    return f"{g.name} — color: {g.color}; material: {g.material}; construction: {g.construction}."


def accessory_sentence(a: Accessory) -> str:
    return (
        f"{a.name} — count: {a.count}; placement: {a.placement}; details: {a.description}."
    )


def compose_outfit_spec() -> str:
    """Return the complete wardrobe and accessory specification."""

    inner, middle, outer, trousers, gloves, boots = OUTFIT
    belt = next(a for a in ACCESSORIES if a.accessory_id == "belt")
    pouch = next(a for a in ACCESSORIES if a.accessory_id == "hip_pouch")
    return (
        "OUTFIT SPECIFICATION — the following wardrobe parameters are fixed. "
        "EXACTLY THREE upper-body layers. "
        f"Layer 1 inner: {garment_sentence(inner)} "
        f"Layer 2 middle: {garment_sentence(middle)} "
        f"Layer 3 outer: {garment_sentence(outer)} "
        f"Necklace: {accessory_sentence(ACCESSORIES[0])} "
        f"Belt: {accessory_sentence(belt)} "
        f"Pouch: {accessory_sentence(pouch)} "
        f"Trousers: {garment_sentence(trousers)} "
        f"Gloves: {garment_sentence(gloves)} "
        f"Boots: {garment_sentence(boots)} "
        f"Extra shirt detail: {SHIRT_LABEL}. {HARDWARE}."
    )


def compose_count_spec() -> str:
    """Return the explicit count rules for every accessory."""

    return (
        "COUNT SPECIFICATION — there is EXACTLY ONE bag/pouch in the whole character design: one small "
        "matte black square flap pouch hanging at her LEFT hip only. Her right hip is completely "
        "empty and carries no bag, no second pouch and no extra strap. One belt only. "
        "One necklace only. Two gloves and two boots are the only paired items. "
        "Both sleeves carry the subtle tone-on-tone contour-line pattern."
    )


def compose_character_en(
    *,
    include_pose: bool = True,
    include_count_spec: bool = True,
) -> str:
    """Compose the canon into a plain English character-parameter sheet."""

    ey = EYES_AND_FACE
    pose_text = ""
    if include_pose:
        p = POSES["signature_walk"]
        pose_text = (
            "POSE — "
            + p.description
            + ". She looks "
            + "calm, cool and unhurried, not startled and not mid-run. Full figure from crown to soles."
        )
    parts = [
        "CHARACTER PARAMETERS — the following identity, hair, face, body, garment, color, "
        "material, accessory, count and pose parameters define yori.",
        (
            f"CHARACTER — {BODY.statement}. "
            f"Skin: {ey.skin}. "
            f"HAIR — {HAIR.cut}; {HAIR.color}; {HAIR.texture}; {HAIR.fringe}. "
            f"Straight, light, crisp hair like fine silk; keep it short and feathery, with both eyes visible. "
            f"EYES — {ey.eyes}. "
            f"MOUTH AND TEMPERAMENT — {ey.mouth}; {ey.expression}."
        ),
        compose_outfit_spec(),
    ]
    if include_count_spec:
        parts.append(compose_count_spec())
    if pose_text:
        parts.append(pose_text)
    parts.append(
        "SUBJECT COUNT — exactly one adult woman; full figure from crown to soles. "
        "Exactly one necklace, one belt, one hip pouch, one pair of gloves and one pair of boots; "
        "no extra bags or accessories."
    )
    return "\n\n".join(parts)


def export_canon() -> dict[str, Any]:
    """Return the full canon as JSON-serialisable data."""

    return {
        "meta": {
            "name": BODY.name,
            "title": "yori · 冷感机能少女 / COOL TECHWEAR HEROINE",
            "version": "1.4.0",
            "license": "CC BY-NC-SA 4.0",
            "license_url": "https://creativecommons.org/licenses/by-nc-sa/4.0/",
            "origin": "Original pure-text anime character design, authored from scratch",
            "design_method": "pure text-first character setting: identity, hair, face, body, colors, materials, garment construction, counts and pose are all defined in words before any text export is composed",
        },
        "identity": asdict(BODY),
        "hair": asdict(HAIR),
        "eyes_and_face": asdict(EYES_AND_FACE),
        "outfit_layers": [asdict(g) for g in OUTFIT],
        "accessories": [asdict(a) for a in ACCESSORIES],
        "extra_details": {"shirt_label": SHIRT_LABEL, "hardware": HARDWARE},
        "colors": COLORS,
        "poses": {k: asdict(v) for k, v in POSES.items()},
        "expressions": [asdict(e) for e in EXPRESSIONS],
        "invariants": INVARIANTS,
    }


def main() -> None:
    validate()
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--spec-only", action="store_true", help="print the outfit and count specifications only")
    parser.add_argument("--json", action="store_true", help="dump the canonical data as JSON")
    parser.add_argument("--no-pose", action="store_true", help="omit the signature walking pose")
    parser.add_argument("--no-count-spec", action="store_true", help="omit the explicit count specification")
    args = parser.parse_args()

    if args.json:
        print(json.dumps(export_canon(), ensure_ascii=False, indent=2))
        return
    if args.spec_only:
        print(compose_outfit_spec())
        print()
        print(compose_count_spec())
        return
    print(
        compose_character_en(
            include_pose=not args.no_pose,
            include_count_spec=not args.no_count_spec,
        )
    )


if __name__ == "__main__":
    main()
