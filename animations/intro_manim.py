from manim import *
import numpy as np

# ------------------------------------------------------------
# TechStop by Hardik – Logo with π + title reveal (no morph)
# Manim CE 0.18+ | 4K/60 ready
# ------------------------------------------------------------

# Palette (blue → cyan gradient)
C1 = "#6C4BFF"   # indigo/violet
C2 = "#25C7F7"   # cyan
BG = "#0E1117"   # dark UI gray/blue
FG = "#C9D2E5"   # cool light-gray for text

# Font (change if Comic Sans MS isn't installed)
FONT = "Comic Sans MS"

def ring(radius=2.9, width=14):
    r = Circle(radius=radius).set_fill(opacity=0)
    r.set_stroke(color=[C1, C2], width=width, opacity=1)
    return r

def pi_mark(scale_fac=3.3):
    t = Text("π", font=FONT).scale(scale_fac)
    t.set_color_by_gradient(C1, C2)
    return t

def rounded_polyline(points, corner=0.22):
    pts = [np.array([*p, 0.0]) if len(p) == 2 else np.array(p) for p in points]
    path = VMobject()
    segs = []
    for i in range(len(pts) - 1):
        a, b = pts[i], pts[i + 1]
        v = b - a
        L = np.linalg.norm(v)
        if L == 0:
            continue
        u = v / L
        inset = min(corner, L / 2)
        a2 = a + u * inset
        b2 = b - u * inset
        if i == 0:
            segs.append(a)
            segs.append(a2)
        else:
            segs.append(a2)
        if i < len(pts) - 2:
            c = pts[i + 1]
            v1 = (a2 - c)
            v2 = (b2 - c)
            ang1 = np.arctan2(v1[1], v1[0])
            ang2 = np.arctan2(v2[1], v2[0])
            diff = (ang2 - ang1 + np.pi) % (2 * np.pi) - np.pi
            arc = Arc(radius=np.linalg.norm(a2 - c), start_angle=ang1, angle=diff, arc_center=c)
            for t in np.linspace(0, 1, 6):
                segs.append(arc.point_from_proportion(t))
        else:
            segs.append(b2)
            segs.append(b)
    path.set_points_as_corners(segs)
    return path

def circuit_group():
    g = VGroup()
    R = 2.85
    node_r = 0.09
    trace_w = 10

    # Left stub
    left_inner = np.array([-1.5, 0.15, 0])
    left_mid   = np.array([-2.15, 0.09, 0])
    left_tip   = np.array([-R + 0.20, 0.0, 0])
    left = rounded_polyline([left_inner, left_mid, left_tip], corner=0.18)
    left.set_stroke(color=[C1, C2], width=trace_w, opacity=1)
    left_node = Dot(point=np.array([-R, 0.0, 0]), radius=node_r, color=WHITE).set_stroke(C1, width=3).set_fill(C2)

    # Bottom vertical
    bot_base = np.array([0.0, -1.55, 0])
    bot_tip  = np.array([0.0, -R + 0.22, 0])
    bottom = rounded_polyline([bot_base, bot_tip], corner=0.01)
    bottom.set_stroke(color=[C1, C2], width=trace_w, opacity=1)
    bottom_node = Dot(point=np.array([0.0, -R, 0]), radius=node_r, color=WHITE).set_stroke(C1, width=3).set_fill(C2)

    # Right angled
    r1 = np.array([1.25, -0.35, 0])
    r2 = np.array([2.05, -0.35, 0])
    r3 = np.array([2.05,  0.85, 0])
    r4 = np.array([R - 0.24, 1.10, 0])
    right = rounded_polyline([r1, r2, r3, r4], corner=0.26)
    right.set_stroke(color=[C1, C2], width=trace_w, opacity=1)

    ang = 32 * DEGREES
    right_node_pos = np.array([R * np.cos(ang), R * np.sin(ang), 0])
    right_node = Dot(point=right_node_pos, radius=node_r, color=WHITE).set_stroke(C1, width=3).set_fill(C2)

    g.add(left, bottom, right, left_node, bottom_node, right_node)
    return g

class LogoMorph(Scene):
    def construct(self):
        self.camera.background_color = BG

        # Core mark
        outer = ring()
        circuits = circuit_group()
        pi = pi_mark()
        pi.set_height(2.4)

        # Build-in
        self.play(Create(outer, run_time=0.8))
        self.play(LaggedStart(
            Create(circuits[0], run_time=0.5),
            Create(circuits[1], run_time=0.5),
            Create(circuits[2], run_time=0.7),
            FadeIn(circuits[3], scale=0.6, run_time=0.3),
            FadeIn(circuits[4], scale=0.6, run_time=0.3),
            FadeIn(circuits[5], scale=0.6, run_time=0.3),
            lag_ratio=0.15
        ))
        self.play(Write(pi, run_time=0.7))
        self.wait(0.2)

        # Soft glow/outline for π (purely decorative)
        pi_outline = pi.copy().set_fill(opacity=0).set_stroke([C1, C2], width=2.6, opacity=0.25)
        self.add(pi_outline)
        self.wait(0.8)
