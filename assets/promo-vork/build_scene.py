#!/usr/bin/env python3
"""Builds the vork scene for the MahBot promo shot.

A dense point cloud (geometry.topology "points" with thousands of points) was tried first
and is a dead end on this build: the ray-tracing BLAS build for it either exceeds the
install-time triangle limit or faults the Metal device. Everything here is therefore
authored spheres, cylinders and tori.


Run: python3 build_scene.py [--out scene.json] [--res 1920x1080] [--duration 8]

The scene is a dark void holding the "kernel": a faceted core inside three
counter-rotating orbital rings, a cage of radial rods and a swarm of particles.
Brand colours are the promo film's teal (#46e3c0) and violet (#9b8cff) converted
to linear Rec.709, which is what vork expects for every colour value.
"""
import argparse
import json
import math
import random

TEAL = [0.061, 0.768, 0.527]
VIOLET = [0.328, 0.262, 1.0]
INK = [0.86, 0.84, 0.82]
BG = [0.0015, 0.0018, 0.003]


VIGNETTE = """
import vork;
struct Inputs { Image source; float strength = 0.6; float radius = 0.55; };
float4 composite(CompositeContext c, Inputs i) {
    float4 col = compositor_sample(i.source, c.uv);
    float2 d = (c.uv - 0.5) * float2(c.size.x / c.size.y, 1.0);
    float v = smoothstep(i.radius, i.radius + 0.85, length(d));
    col.rgb *= 1.0 - i.strength * v;
    return col;
}
"""


def lerp(a, b, t):
    return [a[i] + (b[i] - a[i]) * t for i in range(len(a))]


def emissive(color, luminance, base=None, roughness=0.4, metal=0.0):
    inputs = {
        "base_color": base if base is not None else color,
        "specular_roughness": roughness,
        "base_metalness": metal,
        "emission_color": color,
        "emission_luminance": luminance,
    }
    return {"inputs": inputs}


def bloom_graph(res):
    """Blender-arithmetic bloom pyramid, authored explicitly as std/bloom stages."""
    w, h = res
    graph = []
    graph.append({
        "name": "beauty",
        "material": {
            "program": {
                "source": "import vork; struct Inputs { Image source; }; "
                          "float4 composite(CompositeContext c, Inputs i) { "
                          "return compositor_load(i.source,int2(c.uv*c.size)); }"
            },
            "inputs": {"source": {"channel": "color"}},
        },
    })
    base = 2
    levels = 6
    sizes = []
    for _ in range(levels):
        sizes.append((max(1, w // base), max(1, h // base)))
        base *= 2
    graph.append({
        "name": "b0",
        "resolution": list(sizes[0]),
        "material": {"program": "std/bloom", "inputs": {
            "stage": "prepare", "divisor": 2, "threshold": 0.8,
            "original": {"node": "beauty"}, "source": {"node": "beauty"}}},
    })
    prev = "b0"
    for i in range(1, levels):
        graph.append({
            "name": f"b{i}",
            "resolution": list(sizes[i]),
            "material": {"program": "std/bloom", "inputs": {
                "stage": "downsample", "karis": i == 1, "source": {"node": prev}}},
        })
        prev = f"b{i}"
    prev = f"b{levels-1}"
    for i in range(levels - 2, -1, -1):
        graph.append({
            "name": f"u{i}",
            "resolution": list(sizes[i]),
            "material": {"program": "std/bloom", "inputs": {
                "stage": "upsample", "fine": {"node": f"b{i}"}, "source": {"node": prev}}},
        })
        prev = f"u{i}"
    graph.append({
        "name": "bloom",
        "resolution": 1,
        "material": {"program": "std/bloom", "inputs": {
            "stage": "combine", "original": {"node": "beauty"}, "levels": levels,
            "strength": 0.35, "saturation": 1.05, "source": {"node": prev}}},
    })
    # vignette: the ad frame wants its edges sunk into black
    graph.append({
        "name": "vignette",
        "resolution": 1,
        "material": {
            "program": {"source": VIGNETTE},
            "inputs": {"source": {"node": "bloom"}, "strength": 0.62, "radius": 0.55},
        },
    })
    return graph


def icosphere_edges(subdiv=1):
    """Vertices and edges of a geodesic sphere: icosahedron subdivided `subdiv` times."""
    t = (1.0 + 5 ** 0.5) / 2.0
    verts = [(-1, t, 0), (1, t, 0), (-1, -t, 0), (1, -t, 0),
             (0, -1, t), (0, 1, t), (0, -1, -t), (0, 1, -t),
             (t, 0, -1), (t, 0, 1), (-t, 0, -1), (-t, 0, 1)]
    faces = [(0, 11, 5), (0, 5, 1), (0, 1, 7), (0, 7, 10), (0, 10, 11),
             (1, 5, 9), (5, 11, 4), (11, 10, 2), (10, 7, 6), (7, 1, 8),
             (3, 9, 4), (3, 4, 2), (3, 2, 6), (3, 6, 8), (3, 8, 9),
             (4, 9, 5), (2, 4, 11), (6, 2, 10), (8, 6, 7), (9, 8, 1)]
    verts = [norm(v) for v in verts]

    def midpoint(a, b):
        return norm([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2, (a[2] + b[2]) / 2])

    for _ in range(subdiv):
        cache = {}
        new_faces = []

        def mid(i, j):
            key = (min(i, j), max(i, j))
            if key not in cache:
                verts.append(midpoint(verts[i], verts[j]))
                cache[key] = len(verts) - 1
            return cache[key]

        for a, b, c in faces:
            ab, bc, ca = mid(a, b), mid(b, c), mid(c, a)
            new_faces += [(a, ab, ca), (b, bc, ab), (c, ca, bc), (ab, bc, ca)]
        faces = new_faces

    edges = set()
    for a, b, c in faces:
        for i, j in ((a, b), (b, c), (c, a)):
            edges.add((min(i, j), max(i, j)))
    return verts, faces, sorted(edges)


def norm(v):
    n = math.sqrt(sum(c * c for c in v)) or 1.0
    return [c / n for c in v]


def quat_from_y(d):
    """Quaternion rotating local +Y onto direction d (vork cylinders are Y-axis)."""
    d = norm(d)
    dot = max(-1.0, min(1.0, d[1]))
    if dot > 0.999999:
        return [0.0, 0.0, 0.0, 1.0]
    if dot < -0.999999:
        return [1.0, 0.0, 0.0, 0.0]
    axis = [d[2] * 1.0 - 0.0 * d[1], 0.0 * d[0] - d[2] * 0.0, d[0] * 0.0 - 1.0 * d[0]]
    # cross([0,1,0], d)
    axis = [1.0 * d[2] - 0.0 * d[1], 0.0 * d[0] - 0.0 * d[2], 0.0 * d[1] - 1.0 * d[0]]
    axis = norm(axis)
    angle = math.acos(dot)
    s = math.sin(angle / 2)
    return [round(axis[0] * s, 6), round(axis[1] * s, 6), round(axis[2] * s, 6), round(math.cos(angle / 2), 6)]


def faceted_geometry(subdiv, radius):
    """Flat-shaded geodesic sphere as inline buffers: one normal per facet."""
    verts, faces, _ = icosphere_edges(subdiv)
    pos, nrm, idx = [], [], []
    for a, b, c in faces:
        p = [[verts[k][i] * radius for i in range(3)] for k in (a, b, c)]
        n = norm(cross([p[1][i] - p[0][i] for i in range(3)],
                       [p[2][i] - p[0][i] for i in range(3)]))
        base = len(pos)
        for v in p:
            pos.append([round(x, 6) for x in v])
            nrm.append([round(x, 6) for x in n])
        idx += [base, base + 1, base + 2]
    return {"topology": "triangles",
            "attributes": {"POSITION": {"type": "vec3", "data": pos},
                           "NORMAL": {"type": "vec3", "data": nrm}},
            "indices": {"type": "u32", "data": idx}}


def cross(a, b):
    return [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]]


def rod(name, p0, p1, radius, material):
    """A cylinder from p0 to p1: rotated so its local +Y runs along the segment."""
    length = math.dist(p0, p1)
    mid = [(p0[i] + p1[i]) / 2 for i in range(3)]
    direction = [p1[i] - p0[i] for i in range(3)]
    return {
        "type": "mesh", "name": name,
        "translation": [round(c, 5) for c in mid],
        "rotation": quat_from_y(direction),
        "geometry": {"std": "cylinder", "radius": radius, "height": round(length, 5), "segments": 8},
        "materials": [material],
    }


def build(res=(1920, 1080), duration=8.0, fps=24):
    """The kernel: a faceted jewel held inside two counter-rotating geodesic cages."""
    nodes, anim = [], []

    # ---- jewel core -------------------------------------------------------
    nodes.append({
        "type": "mesh", "name": "core",
        "geometry": faceted_geometry(1, 0.60),
        "materials": ["jewel"],
    })

    jewel_material = {"inputs": {
        "base_color": [0.075, 0.045, 0.30],
        "base_metalness": 1.0,
        "specular_roughness": 0.26,
        "emission_color": VIOLET,
        "emission_luminance": 0.10,
    }}

    # ---- two nested cages -------------------------------------------------
    # A thin rod subtends less than a pixel, so real lighting cannot shape it.
    # Instead the brightness is baked per rod: a gradient across the sphere along
    # the key-light direction, five tiers, which reads as light falling off.
    LIGHT_DIR = norm([-0.62, 0.58, 0.52])

    def tier_material(mat, t, gain):
        m = {"inputs": dict(mat["inputs"])}
        m["inputs"]["emission_luminance"] = round(mat["inputs"]["emission_luminance"] * gain, 4)
        return m

    def tiers(mat, levels=6, low=0.08, high=1.25):
        return [tier_material(mat, i, low + (high - low) * (i / (levels - 1)) ** 1.5)
                for i in range(levels)]

    def cage(name, radius, subdiv, rod_radius, node_radius, mat, spin_axis, turns):
        verts, _f, edges = icosphere_edges(subdiv)
        group = {"type": "node", "name": name, "children": []}
        rod_tiers = tiers(mat)
        node_tiers = tiers({"inputs": {"base_color": [0.02, 0.05, 0.045],
                                       "base_metalness": 0.9,
                                       "specular_roughness": 0.2,
                                       "emission_color": TEAL,
                                       "emission_luminance": 0.9}}, levels=5, low=0.25, high=1.2)
        for k, (a, b) in enumerate(edges):
            p0 = [verts[a][i] * radius for i in range(3)]
            p1 = [verts[b][i] * radius for i in range(3)]
            mid = norm([(p0[i] + p1[i]) / 2 for i in range(3)])
            d = sum(mid[i] * LIGHT_DIR[i] for i in range(3))
            t = max(0.0, min(0.999, (d + 1) / 2))
            group["children"].append(rod(f"{name}e{k}", p0, p1, rod_radius,
                                         rod_tiers[int(t * len(rod_tiers))]))
        for k, v in enumerate(verts):
            d = sum(v[i] * LIGHT_DIR[i] for i in range(3))
            t = max(0.0, min(0.999, (d + 1) / 2))
            group["children"].append({
                "type": "mesh", "name": f"{name}v{k}",
                "translation": [round(c * radius, 5) for c in v],
                "geometry": {"std": "sphere", "radius": node_radius, "segments": 10, "rings": 6},
                "materials": [node_tiers[int(t * len(node_tiers))]],
            })
        keys = []
        steps = 8
        for i in range(steps + 1):
            t = duration * i / steps
            keys.append([round(t, 4), {"euler": [round(spin_axis[j] * turns * 2 * math.pi * i / steps, 5)
                                                 for j in range(3)]}])
        anim.append({"tracks": [{"path": ["nodes", name, "rotation"], "keys": keys,
                                 "interpolation": "LINEAR"}]})
        return group

    outer_mat = {"inputs": {
        "base_color": [0.010, 0.024, 0.022],
        "base_metalness": 1.0,
        "specular_roughness": 0.34,
        "emission_color": TEAL,
        "emission_luminance": 0.26,
    }}
    inner_mat = {"inputs": {
        "base_color": [0.015, 0.040, 0.036],
        "base_metalness": 1.0,
        "specular_roughness": 0.28,
        "emission_color": TEAL,
        "emission_luminance": 0.55,
    }}
    nodes.append(cage("cageOuter", 1.95, 2, 0.0055, 0.014, outer_mat, [0.0, 1.0, 0.0], 0.10))
    nodes.append(cage("cageInner", 1.12, 0, 0.0120, 0.026, inner_mat, [0.0, -1.0, 0.0], 0.22))

    # spokes: jewel to inner cage vertices
    _iv, _if, _ie = icosphere_edges(0)
    spoke_mat = {"inputs": {
        "base_color": [0.012, 0.030, 0.028],
        "base_metalness": 1.0,
        "specular_roughness": 0.25,
        "emission_color": TEAL,
        "emission_luminance": 0.18,
    }}
    spokes = {"type": "node", "name": "spokes", "children": []}
    for k, v in enumerate(_iv):
        p0 = [v[i] * 0.50 for i in range(3)]
        p1 = [v[i] * 1.06 for i in range(3)]
        spokes["children"].append(rod(f"spoke{k}", p0, p1, 0.0060, spoke_mat))
    nodes.append(spokes)

    # ---- orbital rings ----------------------------------------------------
    ring_mat = {"inputs": {
        "base_color": [0.010, 0.028, 0.026],
        "base_metalness": 1.0,
        "specular_roughness": 0.20,
        "emission_color": TEAL,
        "emission_luminance": 0.22,
    }}
    for name, radius, tube, start, spin, turns in (
            ("ringA", 2.55, 0.0075, [0.0, 0.0, 1.12], [0.0, 0.0, 1.0], 0.35),
            ("ringB", 3.25, 0.0055, [0.0, 1.02, 0.30], [0.0, 1.0, 0.0], -0.22)):
        nodes.append({
            "type": "mesh", "name": name,
            "rotation": {"euler": start},
            "geometry": {"std": "torus", "radius": radius, "tube": tube,
                         "segments": 256, "rings": 12},
            "materials": [ring_mat],
        })
        keys = []
        steps = 8
        for i in range(steps + 1):
            t = duration * i / steps
            keys.append([round(t, 4), {"euler": [round(start[j] + spin[j] * turns * 2 * math.pi * i / steps, 5)
                                                 for j in range(3)]}])
        anim.append({"tracks": [{"path": ["nodes", name, "rotation"], "keys": keys,
                                 "interpolation": "LINEAR"}]})

    # ---- a scatter of far specks (small authored spheres, not a point cloud:
    # vork's ray-tracing BLAS blows up on dense point geometry) --------------
    rnd = random.Random(11)
    specks = {"type": "node", "name": "specks", "children": []}
    for i in range(46):
        a = rnd.uniform(0, 2 * math.pi)
        r = rnd.uniform(3.4, 6.2)
        y = rnd.gauss(0, 1.1)
        size = rnd.uniform(0.010, 0.022)
        specks["children"].append({
            "type": "mesh", "name": f"sp{i}",
            "translation": [round(r * math.cos(a), 4), round(y, 4), round(r * math.sin(a), 4)],
            "geometry": {"std": "sphere", "radius": round(size, 4), "segments": 8, "rings": 5},
            "materials": [{"inputs": {
                "emission_color": VIOLET if i % 4 == 0 else TEAL,
                "emission_luminance": 2.2 if i % 4 == 0 else 1.1,
                "specular_roughness": 0.3,
            }}],
        })
    nodes.append(specks)


    # ---- lights -----------------------------------------------------------
    nodes.append({"type": "light", "name": "world", "shape": "environment",
                  "energy": 1.0, "color": [0.020, 0.032, 0.045]})
    nodes.append({"type": "light", "name": "key", "shape": "rectangle",
                  "translation": [-5.6, 4.6, 3.2], "target": [0, 0, 0],
                  "energy": 2600.0, "size": 4.5, "color": TEAL})
    nodes.append({"type": "light", "name": "rim", "shape": "rectangle",
                  "translation": [3.0, -2.4, -5.2], "target": [0, 0, 0],
                  "energy": 2600.0, "size": 2.6, "color": VIOLET})
    nodes.append({"type": "light", "name": "spark", "shape": "rectangle",
                  "translation": [2.4, 5.4, 3.6], "target": [0, 0, 0],
                  "energy": 1600.0, "size": 1.4, "color": [1.0, 0.97, 0.94]})

    # the jewel breathes: emission swells and settles once over the shot
    pulse = []
    for i in range(9):
        t = duration * i / 8
        f = i / 8
        pulse.append([round(t, 4), round(0.08 + 0.12 * (0.5 - 0.5 * math.cos(2 * math.pi * f)), 4)])
    anim.append({"tracks": [{"path": ["materials", "jewel", "inputs", "emission_luminance"],
                             "keys": pulse, "interpolation": "LINEAR"}]})

    # ---- camera -----------------------------------------------------------
    orbit_r, orbit_y = 11.0, 2.4
    nodes.append({
        "type": "camera", "name": "cam",
        "translation": [orbit_r, orbit_y, 0.0], "target": "core",
        "material": {"program": "std/camera", "inputs": {
            "lens": 50.0, "use_dof": True, "aperture_fstop": 2.4,
            "focus_distance": round(orbit_r, 3)}},
    })
    cam_keys = []
    steps = 16
    for i in range(steps + 1):
        t = duration * i / steps
        f = i / steps
        a = math.radians(-30.0) + math.radians(36.0) * f
        rr = orbit_r - 0.7 * f
        cam_keys.append([round(t, 4), [round(rr * math.cos(a), 4),
                                       round(orbit_y - 0.45 * f, 4),
                                       round(rr * math.sin(a), 4)]])
    anim.append({"tracks": [{"path": ["nodes", "cam", "translation"], "keys": cam_keys,
                             "interpolation": "CUBICSPLINE"}]})

    return {
        "version": 2,
        "materials": {"jewel": jewel_material},
        "nodes": nodes,
        "animation": anim,
        "render": {
            "resolution": list(res),
            "fps": fps,
            "duration": duration,
            "background": BG,
            "camera": "cam",
            "display": {"program": "std/agx", "inputs": {"exposure": 0.1, "look": "punchy"}},
            "compositor": bloom_graph(res),
        },
    }


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="scene.json")
    ap.add_argument("--res", default="1920x1080")
    ap.add_argument("--duration", type=float, default=8.0)
    a = ap.parse_args()
    w, h = (int(x) for x in a.res.lower().split("x"))
    with open(a.out, "w") as f:
        json.dump(build((w, h), a.duration), f, indent=1)
    print(f"wrote {a.out} {w}x{h} {a.duration}s")


if __name__ == "__main__":
    main()
